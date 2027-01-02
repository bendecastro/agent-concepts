"""Visible work layout emitted by the scaffold CLI."""
import json
from pathlib import Path
import re
import subprocess
import sys

import pytest

SCAFFOLD = Path(__file__).resolve().parents[1] / "body/scaffold.py"


def test_fresh_scaffold_records_package_version(tmp_path):
    subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--slug', 'demo'], check=True)
    version = json.loads((SCAFFOLD.parents[3] / 'package.json').read_text())['version']
    assert (tmp_path / '.bc-agent/.scaffold-version').read_text() == f'agent-concepts {version}\n'


@pytest.mark.parametrize(('archetype', 'next_section', 'seed_rows'), [
    ('code', 'Work items', ['| Full gate | not measured | — |', '| CI | not measured | — |']),
    ('knowledge', 'Maintenance discipline', []),
])
def test_step_cost_table_is_seeded_by_layout_and_preserves_observations(
    tmp_path, archetype, next_section, seed_rows,
):
    command = [sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--slug', 'demo',
               '--archetype', archetype]
    subprocess.run(command, check=True)
    agents = tmp_path / '.bc-agent/AGENTS.md'
    original = agents.read_text()
    table = original.partition('## Step costs\n')[2].partition(f'## {next_section}\n')[0]
    measured = original
    if table:
        measured = original.replace(table, table.rstrip() + '\n| Review | 38 s | test-run log |\n\n', 1)
    agents.write_text(measured)
    subprocess.run(command, check=True)
    assert ([line for line in table.splitlines() if line.startswith('|')], agents.read_text()) == (
        ['| Step | Observed time | Evidence |', '| --- | --- | --- |', *seed_rows], measured)


def test_fresh_scaffold_records_ideas_review_and_ignores_reminder(tmp_path):
    subprocess.run(['git', 'init', '-q'], cwd=tmp_path, check=True)
    subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--slug', 'demo',
                    '--date', '2026-12-08'], check=True)
    assert 'Last reviewed: 2026-12-08 (0 ideas)' in (tmp_path / 'work/0-ideas.md').read_text().splitlines()
    ignored = subprocess.run(['git', 'check-ignore', '-v', '.ideas-review-reminder'],
                             cwd=tmp_path, check=True, capture_output=True, text=True)
    assert '/.ideas-review-reminder' in ignored.stdout
    subprocess.run([sys.executable, '.bc-agent/scripts/work_index.py', '--check'], cwd=tmp_path, check=True)


def test_scaffold_reports_missing_reminder_ignore_rule_without_overwriting(tmp_path):
    gitignore = tmp_path / '.gitignore'
    gitignore.write_text('/build/\n')
    result = subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--slug', 'demo'],
                            check=True, capture_output=True, text=True)
    assert gitignore.read_text() == '/build/\n'
    assert any('`/.ideas-review-reminder`' in line and 'MIGRATIONS.md#ideas-review-reminders' in line
               for line in result.stdout.splitlines())


def test_existing_scaffold_never_adds_or_changes_stamp(tmp_path):
    vault = tmp_path / '.bc-agent'
    vault.mkdir()
    stamp = vault / '.scaffold-version'
    for extra in ([], ['--force'], ['--allow-earlier-layout']):
        subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--slug', 'demo', *extra], check=True)
        assert not stamp.exists()
    stamp.write_text('agent-concepts old\n')
    for extra in ([], ['--force'], ['--allow-earlier-layout']):
        subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--slug', 'demo', *extra], check=True)
        assert stamp.read_text() == 'agent-concepts old\n'


def test_code_and_ops_generated_text_has_no_retired_paths(tmp_path):
    retired = ('tasks/active.md', 'tasks/completed.md', 'parking-lot',
               'project/overview.md', '.bc-agent/decisions', '.bc-agent/research',
               'out-of-scope', 'scratch/', 'index.md', 'home.md')
    for archetype in ('code', 'ops'):
        root = tmp_path / archetype
        root.mkdir()
        subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(root), '--slug', 'demo', '--archetype', archetype], check=True)
        for path in root.rglob('*.md'):
            text = path.read_text().replace(_module().DEFAULT_PATH_RULE, '').lower()
            assert not any(term in text for term in retired), str(path)


def test_ops_scaffold_keeps_distinct_operations_knowledge(tmp_path):
    subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--slug', 'demo', '--archetype', 'ops'], check=True)
    assert (tmp_path / 'docs/components/README.md').is_file()
    assert not (tmp_path / 'docs/open-questions').exists()
    assert not (tmp_path / '.bc-agent/templates/open-question.md').exists()
    assert not (tmp_path / 'docs/plans').exists()


def test_code_and_ops_layout_table_marks_optional_destinations(tmp_path):
    for archetype in ('code', 'ops'):
        root = tmp_path / archetype
        root.mkdir()
        subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(root), '--slug', 'demo', '--archetype', archetype], check=True)
        rows = (root / '.bc-agent/AGENTS.md').read_text().splitlines()
        for role in ('requirements', 'architecture', 'project-skills', 'project-agents'):
            assert 'created on first need' in next(row for row in rows if row.startswith(f'| {role} |'))
        agents_row = next(row for row in rows if row.startswith('| project-agents |'))
        assert agents_row == ('| project-agents | `.agents/agents/` | created on first need; one `local-<name>.md` '
                              'file per agent, beside `.agents/skills/` |')
        assert 'ask the owner' not in (root / '.bc-agent/AGENTS.md').read_text()


def test_code_and_ops_runway_uses_visible_work_and_research(tmp_path):
    for archetype in ('code', 'ops'):
        root = tmp_path / archetype
        root.mkdir()
        subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(root), '--slug', 'demo', '--archetype', archetype], check=True)
        text = (root / '.bc-agent/conventions/architecture-runway.md').read_text()
        assert 'git log' in text
        assert '-- docs/research' in text
        assert '-- docs work' in text
        assert '.bc-agent/tasks' not in text


# --- helpers for the exact-behaviour tests below ------------------------------

import hashlib
import os
import importlib.util
import re

import pytest

VISIBLE = ('code', 'ops', 'hybrid')
BASE_COMMIT = 'e27f2e6'


def _module():
    spec = importlib.util.spec_from_file_location('scaffold', SCAFFOLD)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _run(root, archetype, *extra, script=SCAFFOLD):
    return subprocess.run(
        [sys.executable, str(script), '--root', str(root), '--slug', 'demo',
         '--date', '2026-01-02', '--archetype', archetype, *extra],
        check=True, capture_output=True, text=True).stdout


@pytest.mark.parametrize('archetype', VISIBLE)
def test_generated_work_rules_resume_unfinished_active_items_first(tmp_path, archetype):
    _run(tmp_path, archetype)
    rules = ' '.join((tmp_path / '.bc-agent/AGENTS.md').read_text().split())
    assert ('When told to carry on without a named item, follow **Session handoffs first** in the root '
            '`AGENTS.md`, then read every item in `work/2-active/`.') in rules
    assert ('| Start non-trivial work | Follow **Session handoffs first** in the root `AGENTS.md`, '
            'then read the items in `work/2-active/`') in rules
    assert 'Unfinished active work comes before new items from `work/order.md`.' in rules
    assert 'Before taking an active item, check its `Held by:` line and recent commits for a live holder.' in rules
    assert 'If another agent is still working on it, ask that agent rather than take the item.' in rules


@pytest.mark.parametrize('archetype', VISIBLE)
def test_generated_work_rules_give_each_item_line_one_writer(tmp_path, archetype):
    _run(tmp_path, archetype)
    rules = ' '.join((tmp_path / '.bc-agent/AGENTS.md').read_text().split())
    assert 'Whoever builds a step ticks its checkbox in the change that lands it' in rules
    assert 'committing the regenerated index with the tick' in rules
    assert 'the session that runs review and the gate (the driver) writes the step\'s `Review:` and `Gate:` lines and the blocking-review count on the item\'s `Rounds:` line' in rules
    assert 'Reviewers never edit the item.' in rules


@pytest.mark.parametrize('archetype', (*VISIBLE, 'learning', 'knowledge'))
def test_generated_text_does_not_assume_master(tmp_path, archetype):
    _run(tmp_path, archetype)
    for path in tmp_path.rglob('*'):
        if path.is_file():
            assert not re.search(r'\bmaster\b', path.read_text()), str(path.relative_to(tmp_path))


def _with_session_handoffs(source):
    """Add the intended session-handoff changes (decision 0007) to an older scaffold's vault text."""
    module = _module()
    root_line = module.SESSION_HANDOFFS_FIRST.replace('__ACTIVE_WORK__', '.bc-agent/tasks/active.md')
    pointer = module.ACTIVE[module.ACTIVE.index('## Session handoffs'):]
    for old, new in (
        ('        "AGENTS.md": VAULT_AGENTS,\n',
         '        "AGENTS.md": VAULT_AGENTS,\n        ".gitignore": "handoffs/\\n",\n'),
        ('agent wiki at `.bc-agent/`.\n\nBefore making',
         f'agent wiki at `.bc-agent/`.\n\n{root_line}\nBefore making'),
        ('## Temporary handoff notes\n\n_None right now._\n', pointer),
    ):
        assert source.count(old.encode()) == 1, old
        source = source.replace(old.encode(), new.encode())
    return source


def _base_scaffold(tmp_path):
    shown = subprocess.run(
        ['git', 'show', f'{BASE_COMMIT}:concepts/bc-setup-project/body/scaffold.py'],
        cwd=SCAFFOLD.parent, capture_output=True)
    if shown.returncode != 0:
        pytest.skip(f'base commit {BASE_COMMIT} is not available (shallow clone or export)')
    base = tmp_path / 'base_scaffold.py'
    # Normalize the intentional skill renames, guide move and executor preflight guidance
    # changes before comparing the otherwise unchanged vault output.
    renamed = shown.stdout.replace(b'bc-plan-to-' + b'issues', b'bc-draft-to-ready')
    renamed = renamed.replace(b'bc-drain-' + b'issues', b'bc-ready-to-done')
    renamed = renamed.replace(b'$AGENT_CONCEPTS/docs/' + b'pipeline.md', b'$AGENT_CONCEPTS/docs/guides/pipeline.md')
    renamed = re.sub(
        rb'- \*\*Authorization\.\*\* The executor\'s preflight[^\n]*\n(?:  [^\n]*\n)+',
        b'- **Authorization.** Follow `/bc-ready-to-done` preflight for the target-branch push, including its\n'
        b'  local-only fallback. Claim refs and issue mutations need separate authorization.\n',
        renamed, count=1)
    renamed = renamed.replace(
        b'Confirm this repo is authorized in `policies/publish.yaml` before the first AFK drain.',
        b'Follow `/bc-ready-to-done` preflight before the first AFK drain.')
    renamed = renamed.replace(
        b"authorize this repo in policies/publish.yaml if you'll run /bc-ready-to-done AFK; ",
        b'follow /bc-ready-to-done preflight before an AFK drain; ')
    renamed = renamed.replace(b'issue-' + b'slicing', b'bc-plan-slicing')
    # Every public skill gained the bc- prefix (2026-11-25, decision 0001).
    public = json.loads((SCAFFOLD.parents[3] / 'concepts/public-skills.json').read_text())['skills']
    names = b'|'.join(re.escape(n[3:].encode()) for n in sorted(public, key=len, reverse=True))
    renamed = re.sub(rb'(`/?|\[)(' + names + rb')(?=[`\]])', rb'\1bc-\2', renamed)
    renamed = re.sub(rb'(concepts/)(' + names + rb')(?=/)', rb'\1bc-\2', renamed)
    renamed = re.sub(rb'the (guardrails|teach|handoff) skill', rb'the bc-\1 skill', renamed)
    base.write_bytes(_with_session_handoffs(renamed))
    return base


def _scaffold(tmp_path, archetype):
    root = tmp_path / archetype
    root.mkdir()
    _run(root, archetype)
    return root


def _files(root):
    return {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}


def _snapshot(root):
    return {rel: (hashlib.sha256((root / rel).read_bytes()).hexdigest(), (root / rel).stat().st_mtime_ns)
            for rel in _files(root)}


@pytest.mark.parametrize('archetype', ['learning', 'knowledge'])
def test_vault_executor_defers_publish_authority_to_pipeline_preflight(tmp_path, archetype):
    output = _run(tmp_path, archetype)
    workflow = (tmp_path / '.bc-agent/conventions/planning-workflow.md').read_text()
    authorization = workflow.split('- **Authorization.** ', 1)[1].split('- **Validation gate.**', 1)[0]
    assert 'Follow `/bc-ready-to-done` preflight' in authorization
    assert 'local-only fallback' in authorization
    assert 'Claim refs and issue mutations need separate authorization.' in authorization
    assert 'publish.yaml' not in authorization
    for rel in sorted(_files(tmp_path)):
        assert 'policies/publish.yaml' not in (tmp_path / rel).read_text(), rel
    assert 'policies/publish.yaml' not in output


CODE_FILES = {
    'AGENTS.md',
    '.gitignore',
    '.bc-agent/.gitignore',
    '.bc-agent/AGENTS.md',
    '.bc-agent/map.md',
    '.bc-agent/log.md',
    '.bc-agent/.scaffold-version',
    '.bc-agent/conventions/architecture-runway.md',
    '.bc-agent/conventions/file-layout.md',
    '.bc-agent/conventions/git-and-commit-policy.md',
    '.bc-agent/conventions/validation.md',
    '.bc-agent/references/agent-skills.md',
    '.bc-agent/references/commands.md',
    '.bc-agent/templates/adr.md',
    '.bc-agent/templates/work-item.md',
    '.bc-agent/scripts/work_index.py',
    '.bc-agent/scripts/work_index_pre_commit.py',
    '.bc-agent/scripts/work_spent.py',
    'docs/glossary.md',
    'work/0-ideas.md',
    'work/README.md',
    'work/1-shelved/.gitkeep',
    'work/1-drafts/.gitkeep',
    'work/1-ready/.gitkeep',
    'work/2-active/.gitkeep',
    'work/3-done/.gitkeep',
    'work/4-dropped/.gitkeep',
    'docs/decisions/.gitkeep',
    'docs/research/.gitkeep',
    'docs/design/README.md',
    'docs/guardrails/README.md',
    'scripts/gate',
}
OPS_FILES = CODE_FILES | {
    '.bc-agent/templates/component.md',
    '.bc-agent/templates/finding.md',
    'docs/components/README.md',
}
HYBRID_FILES = OPS_FILES | {
    '.bc-agent/index.md',
    '.bc-agent/learning/plan.md',
    '.bc-agent/learning/review.md',
    '.bc-agent/learning/notes.md',
    '.bc-agent/learning/records/.gitkeep',
    '.bc-agent/sources/README.md',
    '.bc-agent/concepts/README.md',
    '.bc-agent/concepts/entities/README.md',
    '.bc-agent/concepts/syntheses/README.md',
    '.bc-agent/questions/README.md',
    '.bc-agent/sessions/README.md',
    '.bc-agent/references/teach-skill.md',
    '.bc-agent/references/teach-resources.md',
    '.bc-agent/templates/learning-session.md',
}


@pytest.mark.parametrize('archetype, expected', [
    ('code', CODE_FILES), ('ops', OPS_FILES), ('hybrid', HYBRID_FILES)])
def test_visible_scaffold_generates_exact_file_list(tmp_path, archetype, expected):
    assert _files(_scaffold(tmp_path, archetype)) == expected


# Only these substitutions are expected in the six generated pages.
INSTALLED_PATHS = (
    (b'Read the canonical teach instructions and formats from\n`<agent-concepts>/concepts/bc-teach/body/`.',
     b'Read `SKILL.md` and the formats in the installed `bc-teach` skill.'),
    (b'The bc loop skills are canonical in `$AGENT_CONCEPTS/concepts/<skill>/body/SKILL.md`\n'
     b'and are normally deployed into `~/.pi/agent/skills/<skill>` and `~/.agents/skills/<skill>`\nvia symlink.',
     b'Read `SKILL.md` in each installed bc loop skill.'),
    (b'`docs/adr/` files. See `$AGENT_CONCEPTS/docs/guides/pipeline.md` for the loop.', b'`docs/adr/` files.'),
    *((b'`<agent-concepts>/concepts/bc-teach/body/' + name + b'-FORMAT.md`',
       b'`' + name + b'-FORMAT.md` in the installed `bc-teach` skill')
      for name in (b'MISSION', b'REVIEW', b'RESOURCES')),
)


@pytest.mark.parametrize('archetype', ['learning', 'knowledge'])
def test_vault_archetypes_output_is_byte_identical_to_base(tmp_path, archetype):
    base = _base_scaffold(tmp_path)
    old, new = tmp_path / 'old', tmp_path / 'new'
    old.mkdir()
    new.mkdir()
    _run(old, archetype, script=base)
    _run(new, archetype)
    assert _files(new) == _files(old)
    for rel in _files(old):
        expected = (old / rel).read_bytes()
        for previous, installed in INSTALLED_PATHS:
            expected = expected.replace(previous, installed)
        assert (new / rel).read_bytes() == expected, rel


CODE_ROLES = {
    'work-shelved': 'work/1-shelved/',
    'work-drafts': 'work/1-drafts/',
    'work-ready': 'work/1-ready/',
    'work-active': 'work/2-active/',
    'work-done': 'work/3-done/',
    'work-dropped': 'work/4-dropped/',
    'ideas': 'work/0-ideas.md',
    'decisions': 'docs/decisions/',
    'research': 'docs/research/',
    'glossary': 'docs/glossary.md',
    'requirements': 'docs/PRD.md',
    'architecture': 'ARCHITECTURE.md',
    'project-skills': '.agents/skills/',
    'project-agents': '.agents/agents/',
}


@pytest.mark.parametrize('archetype', VISIBLE)
def test_where_things_go_roles_resolve_in_scaffolded_tree(tmp_path, archetype):
    module = _module()
    root = _scaffold(tmp_path, archetype)
    text = (root / '.bc-agent/AGENTS.md').read_text()
    roles = module.parse_where_things_go(text)
    assert set(module.LAYOUT_ROLES) <= set(roles)
    if archetype == 'code':
        assert roles == CODE_ROLES
    else:
        assert {role: roles[role] for role in CODE_ROLES} == CODE_ROLES
        assert roles['components'] == 'docs/components/'
        assert 'open-questions' not in roles
    if archetype == 'hybrid':
        assert roles['teach-workspace'] == '.bc-agent/references/teach-skill.md'
    assert roles['project-agents'] == '.agents/agents/'
    notes = {row.split('|')[1].strip(): row for row in text.splitlines() if row.startswith('| ')}
    for role, path in roles.items():
        if path and 'created on first need' not in notes[role]:
            assert (root / path).exists(), (role, path)


LINK = re.compile(r'\[[^\]]*\]\(([^)\s]+)\)')


@pytest.mark.parametrize('archetype', VISIBLE)
def test_generated_markdown_links_resolve(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    generated = {root / rel for rel in _files(root)}
    broken = []
    for path in root.rglob('*.md'):
        for target in LINK.findall(path.read_text()):
            if re.match(r'[a-z]+:', target) or target.startswith('#'):
                continue
            resolved = (path.parent / target.split('#', 1)[0]).resolve()
            if resolved not in generated and not (target.endswith('/') and resolved.is_dir()):
                broken.append(f'{path.relative_to(root)} -> {target}')
    assert broken == []


@pytest.mark.parametrize('archetype', VISIBLE)
def test_work_item_template_has_lifecycle_fields_and_no_plan_template(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    text = (root / '.bc-agent/templates/work-item.md').read_text()
    for field in ('Why:', 'Done when:', 'Stage:', 'Issue:', 'Source:', 'Who else runs this:', '## Steps', '## Outcome'):
        assert field in text
    assert 'Status:' not in text
    assert not (root / '.bc-agent/templates/plan.md').exists()


@pytest.mark.parametrize('archetype', VISIBLE)
def test_second_run_changes_nothing(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    before = _snapshot(root)
    out = _run(root, archetype)
    assert _snapshot(root) == before
    assert 'Nothing to do' in out


@pytest.mark.parametrize('archetype', VISIBLE)
def test_dry_run_creates_nothing(tmp_path, archetype):
    out = _run(tmp_path, archetype, '--dry-run')
    assert 'Would create' in out
    assert list(tmp_path.iterdir()) == []


def test_hybrid_generated_text_has_no_retired_paths(tmp_path):
    retired = ('tasks/active.md', 'tasks/completed.md', 'parking-lot', '.bc-agent/decisions',
               '.bc-agent/research', 'out-of-scope', 'scratch/', 'home.md')
    root = _scaffold(tmp_path, 'hybrid')
    rule = _module().DEFAULT_PATH_RULE
    found = [(str(p.relative_to(root)), term) for p in root.rglob('*.md')
             for term in retired if term in p.read_text().replace(rule, '').lower()]
    assert found == []


def _raw(root, archetype, *extra, script=SCAFFOLD):
    return subprocess.run(
        [sys.executable, str(script), '--root', str(root), '--slug', 'demo',
         '--date', '2026-01-02', '--archetype', archetype, *extra],
        capture_output=True, text=True)


def _write(root, files):
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text)


# --- earlier-layout projects ---------------------------------------------------

EARLIER_LAYOUT = {
    'code': {'.bc-agent/tasks/active.md': '# Active\n\n- my task\n',
             '.bc-agent/project/overview.md': '# Overview\n\nmine\n',
             '.bc-agent/index.md': '# Index\n\ncustom\n',
             '.bc-agent/AGENTS.md': '# Custom vault instructions\n\nkeep me\n'},
    'ops': {'.bc-agent/components/README.md': '# Components\n\nweb host\n',
            '.bc-agent/findings/README.md': '# Findings\n',
            '.bc-agent/open-questions/README.md': '# Open questions\n',
            '.bc-agent/plans/README.md': '# Plans\n'},
    'hybrid': {'.bc-agent/decisions/adr-0001.md': '# ADR\n'},
}


@pytest.mark.parametrize('archetype', VISIBLE)
def test_earlier_layout_is_refused_before_any_write(tmp_path, archetype):
    _write(tmp_path, EARLIER_LAYOUT[archetype])
    before = _snapshot(tmp_path)
    result = _raw(tmp_path, archetype)
    assert result.returncode != 0
    assert _snapshot(tmp_path) == before
    for rel in EARLIER_LAYOUT[archetype]:
        if rel != '.bc-agent/AGENTS.md':
            assert rel.split('/')[1] in result.stdout
    assert 'nothing was written' in result.stdout
    assert 'separate, explicit step' in result.stdout
    assert '--allow-earlier-layout' in result.stdout


@pytest.mark.parametrize('rel', [
    '.bc-agent/tasks/active.md', '.bc-agent/decisions/x.md', '.bc-agent/research/README.md',
    '.bc-agent/scratch/.gitkeep', '.bc-agent/out-of-scope/.gitkeep', '.bc-agent/home.md',
    '.bc-agent/components/README.md', '.bc-agent/findings/README.md',
    '.bc-agent/open-questions/README.md', '.bc-agent/plans/README.md',
    '.bc-agent/conventions/planning-workflow.md', '.bc-agent/templates/plan.md'])
def test_each_earlier_layout_path_is_detected(tmp_path, rel):
    _write(tmp_path, {rel: 'old\n'})
    result = _raw(tmp_path, 'ops')
    assert result.returncode != 0
    assert rel.removeprefix('.bc-agent/').split('/')[0] in result.stdout or rel.removeprefix('.bc-agent/') in result.stdout


def test_hybrid_does_not_count_its_own_teach_catalog(tmp_path):
    _write(tmp_path, {'.bc-agent/index.md': '# Catalog\n'})
    assert _raw(tmp_path, 'hybrid').returncode == 0


def test_hybrid_counts_project_folder_as_earlier_layout(tmp_path):
    _write(tmp_path, {'.bc-agent/project/overview.md': '# Teach\n'})
    result = _raw(tmp_path, 'hybrid')
    assert result.returncode != 0
    assert 'project' in result.stdout


@pytest.mark.parametrize('archetype', VISIBLE)
def test_allow_earlier_layout_creates_missing_files_beside_old_ones(tmp_path, archetype):
    _write(tmp_path, EARLIER_LAYOUT[archetype])
    out = _run(tmp_path, archetype, '--allow-earlier-layout')
    for rel, text in EARLIER_LAYOUT[archetype].items():
        assert (tmp_path / rel).read_text() == text
    assert (tmp_path / 'work/0-ideas.md').is_file()
    assert 'earlier-layout paths exist under .bc-agent' in out


# --- --force scope -------------------------------------------------------------

def test_force_never_overwrites_project_files_outside_bc_agent(tmp_path):
    root = _scaffold(tmp_path, 'ops')
    mine = {'docs/glossary.md': 'my terms\n', 'work/0-ideas.md': 'my ideas\n',
            'docs/components/README.md': 'my hosts\n',
            'AGENTS.md': 'my root\n', '.bc-agent/log.md': 'old log\n'}
    _write(root, mine)
    _run(root, 'ops', '--force')
    for rel, text in mine.items():
        if rel == '.bc-agent/log.md':
            assert (root / rel).read_text() != text
        else:
            assert (root / rel).read_text() == text, rel


# --- generated text --------------------------------------------------------------

@pytest.mark.parametrize('archetype', VISIBLE)
def test_stage_folders_keep_gitkeep_permanently(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/conventions/file-layout.md').read_text()
    assert 'keep their `.gitkeep`' in text
    assert 'remove it' not in text


@pytest.mark.parametrize('archetype', VISIBLE)
def test_codebase_docs_scope_excludes_table_records(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    root_agents = ' '.join((root / 'AGENTS.md').read_text().split())
    assert 'follow `bc-codebase-docs`' in root_agents
    assert 'does not apply to the paths named in the "Where things go" table' in root_agents
    skills = ' '.join((root / '.bc-agent/references/agent-skills.md').read_text().split())
    assert 'not the paths named in the "Where things go" table' in skills
    assert 'not this vault' not in skills


@pytest.mark.parametrize('archetype', VISIBLE)
def test_agents_redirects_skill_default_paths_to_table(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/AGENTS.md').read_text()
    rule = _module().DEFAULT_PATH_RULE
    assert rule in text
    for example in ('`docs/adr/`', '`.bc-agent/project/overview.md`', '`.bc-agent/out-of-scope/`'):
        assert example in rule
    assert 'Why:' in rule
    assert text.index(rule) < text.index('## Work items')


@pytest.mark.parametrize('archetype', VISIBLE)
def test_next_number_counts_month_folders(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/AGENTS.md').read_text()
    flat = ' '.join(text.split())
    assert 'including the month folders under `3-done/` and `4-dropped/`, plus one' in flat
    assert 'three or more digits' in flat and '`1000-' in flat


@pytest.mark.parametrize('archetype', VISIBLE)
def test_work_items_rules_cover_number_and_index_merge_conflicts(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/AGENTS.md').read_text()
    work = text.split('## Work items')[1].split('\n## ')[0]
    flat = ' '.join(work.split())
    assert ('When a merge brings two items with the same number, use `git mv` to give '
            'the item that landed later the next free number') in flat
    assert 'then fix its `work/order.md` entry and links to it' in flat
    assert ('If `work/README.md` conflicts inside the generated markers, take either side '
            'of that block and rerun `python3 .bc-agent/scripts/work_index.py` instead of editing it by hand') in flat


@pytest.mark.parametrize('archetype', ['code', 'ops'])
def test_code_and_ops_skill_map_has_no_vault_wording(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/references/agent-skills.md').read_text()
    assert 'vault' not in text.lower()
    assert 'index' not in text.lower()
    assert 'code/hybrid' not in text
    assert 'architecture-runway.md' in text


@pytest.mark.parametrize('archetype', ['ops', 'hybrid'])
def test_ops_templates_are_linked_and_used(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    map_text = (root / '.bc-agent/map.md').read_text()
    for name in ('component', 'finding'):
        assert f'[templates/{name}.md](templates/{name}.md)' in map_text
    assert 'open-question' not in map_text
    agents = (root / '.bc-agent/AGENTS.md').read_text()
    assert 'under `docs/components/` from [templates/component.md](templates/component.md)' in agents
    assert 'under `docs/research/` from [templates/finding.md](templates/finding.md)' in agents


def test_code_map_and_agents_do_not_mention_ops_templates(tmp_path):
    root = _scaffold(tmp_path, 'code')
    assert 'templates/component.md' not in (root / '.bc-agent/map.md').read_text()
    assert 'docs/components/' not in (root / '.bc-agent/AGENTS.md').read_text()


@pytest.mark.parametrize('archetype', VISIBLE)
def test_open_questions_live_in_work_items(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    text = (root / '.bc-agent/AGENTS.md').read_text()
    rule = ' '.join(text[text.index('## Work items'):text.index('## Keep it current')].split())
    assert 'An unanswered question that blocks a piece of work is a step in that work item' in rule
    assert 'a planned work item whose answer lands in `docs/research/`' in rule
    assert 'a line in `work/0-ideas.md`' in rule
    assert 'Why: `work/` stays the single place that shows what is pending' in rule
    generated = ' '.join(p.read_text() for p in root.rglob('*.md'))
    assert 'open-questions/' not in generated


def test_hybrid_shares_the_docs_glossary_with_teach(tmp_path):
    root = _scaffold(tmp_path, 'hybrid')
    agents = (root / '.bc-agent/AGENTS.md').read_text()
    rows = {row.split('|')[1].strip(): row for row in agents.splitlines() if row.startswith('| ')}
    assert 'teach' not in rows['glossary']
    assert '`docs/glossary.md`' in rows['teach-workspace']
    assert 'project/overview.md' not in rows['teach-workspace']
    section = ' '.join(agents[agents.index('## Hosted teach workspace'):].split())
    assert 'shared with the project' in section
    assert 'project/overview.md' not in section
    assert 'overview' not in (root / '.bc-agent/index.md').read_text()


def test_hybrid_points_orientation_at_table_and_links_teach_pages(tmp_path):
    root = _scaffold(tmp_path, 'hybrid')
    agents = (root / '.bc-agent/AGENTS.md').read_text()
    assert 'Project orientation is the "Where things go" table above, not `index.md`' in ' '.join(agents.split())
    map_text = (root / '.bc-agent/map.md').read_text()
    assert '[references/teach-skill.md](references/teach-skill.md)' in map_text
    assert '[index.md](index.md)' in map_text


@pytest.mark.parametrize('archetype', VISIBLE)
def test_visible_log_seed_names_visible_layout(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/log.md').read_text()
    assert 'vault' not in text
    assert '`work/`' in text


@pytest.mark.parametrize('archetype', VISIBLE)
def test_existing_root_agents_note_names_where_things_go(tmp_path, archetype):
    _write(tmp_path, {'AGENTS.md': '# mine\n'})
    out = _run(tmp_path, archetype)
    assert 'search-first' not in out
    assert '"Where things go" table' in out


# --- upgrade notes ----------------------------------------------------------------

def test_map_note_ignores_inline_code_for_paths_outside_bc_agent(tmp_path):
    module = _module()
    root = _scaffold(tmp_path, 'code')
    (root / '.bc-agent/map.md').write_text('# Map\n\n- `work/` — work items\n- [log.md](log.md)\n')
    assert not any('real Markdown links' in note for note in module.upgrade_notes(root, 'code'))
    (root / '.bc-agent/map.md').write_text('# Map\n\n- `log.md`\n')
    assert any('real Markdown links' in note for note in module.upgrade_notes(root, 'code'))


def test_table_note_uses_the_parser(tmp_path):
    module = _module()
    root = _scaffold(tmp_path, 'code')
    agents = root / '.bc-agent/AGENTS.md'
    agents.write_text('# A\n\n## Where things go\n| Role | Path | Notes |\n| --- | --- | --- |\n| glossary | `glossary.md` | x |\n')
    assert not any('Where things go' in note for note in module.upgrade_notes(root, 'code'))
    agents.write_text('# A\n\n## Where things go\n\nnothing here\n')
    assert any('Where things go' in note for note in module.upgrade_notes(root, 'code'))
    agents.write_text('# A\n')
    assert any('Where things go' in note for note in module.upgrade_notes(root, 'code'))


# --- parser contract ----------------------------------------------------------------

TABLE_HEAD = '| Role | Path | Notes |\n| :--- | --- | --- |\n'


@pytest.mark.parametrize('row, expected', [
    ('| decisions | `docs/decisions/` | x |', 'docs/decisions/'),
    ('| decisions | decisions/ | x |', 'decisions/'),
    ('| decisions |  decisions/  | x | extra |', 'decisions/'),
    ('| project-agents | — | x |', ''),
    ('| project-agents | - | x |', ''),
    ('| project-agents |  | x |', ''),
])
def test_parse_where_things_go_path_cells(row, expected):
    text = f'# A\n\n## Where things go\n\n{TABLE_HEAD}{row}\n'
    assert _module().parse_where_things_go(text) == {row.split('|')[1].strip(): expected}


@pytest.mark.parametrize('heading', ['## Where things go  ', '## Where things go\r'])
def test_parse_where_things_go_tolerates_trailing_space_and_crlf(heading):
    text = f'# A\n\n{heading}\n\n{TABLE_HEAD}| glossary | `glossary.md` | x |\n'.replace('\n', '\r\n' if heading.endswith('\r') else '\n')
    text = text.replace('\r\r', '\r')
    assert _module().parse_where_things_go(text) == {'glossary': 'glossary.md'}


@pytest.mark.parametrize('text', [
    '# Agents\n\n## Something else\n\n| a | b |\n',
    '# Agents\n\n### Where things go\n\n| Role | Path |\n| --- | --- |\n| glossary | `g.md` |\n',
    '# Agents\n\nSee ## Where things go below\n',
])
def test_parse_where_things_go_rejects_missing_heading(text):
    with pytest.raises(ValueError):
        _module().parse_where_things_go(text)


def test_parse_where_things_go_rejects_heading_without_rows():
    with pytest.raises(ValueError):
        _module().parse_where_things_go(f'# A\n\n## Where things go\n\n{TABLE_HEAD}\n## Next\n')


def test_parse_where_things_go_rejects_duplicate_role():
    text = f'# A\n\n## Where things go\n\n{TABLE_HEAD}| glossary | `a.md` | x |\n| glossary | `b.md` | y |\n'
    with pytest.raises(ValueError):
        _module().parse_where_things_go(text)


# --- learning and knowledge unchanged ------------------------------------------------

@pytest.mark.parametrize('archetype', ['learning', 'knowledge'])
def test_vault_archetypes_printed_output_matches_base(tmp_path, archetype):
    base = _base_scaffold(tmp_path)
    outputs = []
    for script in (base, SCAFFOLD):
        root = tmp_path / 'root'
        if root.exists():
            subprocess.run(['rm', '-rf', str(root)], check=True)
        root.mkdir()
        _write(root, {'AGENTS.md': '# mine\n', '.bc-agent/map.md': '# Map\n\n- `log.md`\n'})
        runs = [_raw(root, archetype, script=script), _raw(root, archetype, script=script),
                _raw(root, archetype, '--force', script=script)]
        outputs.append([(r.returncode, r.stdout, r.stderr) for r in runs])
    # The older scaffold has no note for a root file without the session-handoff line.
    outputs[1] = [(code, ''.join(line for line in out.splitlines(True) if '#session-handoffs)' not in line), err)
                  for code, out, err in outputs[1]]
    assert outputs[1] == outputs[0]


def test_runway_tells_agent_to_substitute_table_paths(tmp_path):
    text = (_scaffold(tmp_path, 'code') / '.bc-agent/conventions/architecture-runway.md').read_text()
    assert 'substitute the research and work paths from the "Where things go" table' in ' '.join(text.split())


def test_map_note_ignores_inline_code_for_outside_paths_created_on_first_need(tmp_path):
    module = _module()
    root = _scaffold(tmp_path, 'code')
    (root / '.bc-agent/map.md').write_text('# Map\n\n- `docs/PRD.md` — created on first need\n')
    assert not any('real Markdown links' in note for note in module.upgrade_notes(root, 'code'))


def test_hybrid_root_glossary_is_not_standalone_teach_state_on_case_insensitive_fs(tmp_path):
    module = _module()
    root = tmp_path
    (root / 'glossary.md').write_text('# Legacy glossary\n')
    _run(root, 'hybrid')
    real_exists = Path.exists

    def case_insensitive_exists(path, *args, **kwargs):
        # Simulate a case-insensitive filesystem: GLOSSARY.md answers for glossary.md.
        parent = path.parent
        if real_exists(parent) and parent.is_dir():
            return any(entry.name.lower() == path.name.lower() for entry in parent.iterdir())
        return real_exists(path, *args, **kwargs)

    from unittest import mock
    with mock.patch.object(Path, 'exists', case_insensitive_exists):
        notes = module._teach_notes(root)
    assert not any('standalone teach state' in note for note in notes), notes
    (root / 'GLOSSARY.md').write_text('# Teach glossary\n')
    names = {entry.name for entry in root.iterdir()}
    if 'glossary.md' in names and 'GLOSSARY.md' in names:  # only a case-sensitive filesystem holds both
        assert any('standalone teach state' in note for note in module._teach_notes(root))


@pytest.mark.parametrize('archetype', VISIBLE)
def test_agent_extras_is_an_optional_role_the_scaffold_does_not_generate(tmp_path, archetype):
    module = _module()
    assert module.OPTIONAL_LAYOUT_ROLES == ('agent-extras',)
    assert 'agent-extras' not in module.LAYOUT_ROLES
    roles = module.parse_where_things_go((_scaffold(tmp_path, archetype) / '.bc-agent/AGENTS.md').read_text())
    assert 'agent-extras' not in roles
    linter = importlib.util.spec_from_file_location(
        'wiki_lint_roles', SCAFFOLD.parents[2] / 'bc-wiki-maintain/body/wiki_lint.py')
    lint_module = importlib.util.module_from_spec(linter)
    linter.loader.exec_module(lint_module)
    assert lint_module.AGENT_EXTRAS_ROLE == 'agent-extras'


def test_hybrid_teach_adapter_does_not_offer_log_promotion(tmp_path):
    root = _scaffold(tmp_path, 'hybrid')
    adapter = (root / '.bc-agent/references/teach-skill.md').read_text()
    assert 'promote ordinary host evidence' not in adapter
    assert 'does not promote log entries in this layout' in adapter


# --- work index (Stages line, Stage rule, generated table) -------------------

WORK_INDEX = Path(__file__).resolve().parents[1] / 'body/work_index.py'


@pytest.mark.parametrize('archetype', VISIBLE)
def test_scaffold_copies_the_shared_work_index_script(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    assert (root / '.bc-agent/scripts/work_index.py').read_bytes() == WORK_INDEX.read_bytes()


def test_force_refreshes_the_work_index_script(tmp_path):
    root = _scaffold(tmp_path, 'code')
    (root / '.bc-agent/scripts/work_index.py').write_text('old\n')
    _run(root, 'code', '--force')
    assert (root / '.bc-agent/scripts/work_index.py').read_bytes() == WORK_INDEX.read_bytes()


@pytest.mark.parametrize('archetype', VISIBLE)
def test_work_item_template_has_stage_directly_under_done_when(tmp_path, archetype):
    lines = (_scaffold(tmp_path, archetype) / '.bc-agent/templates/work-item.md').read_text().splitlines()
    done = next(i for i, line in enumerate(lines) if line.startswith('Done when:'))
    assert lines[done + 1].startswith('Stage: ')
    assert 'Status:' not in '\n'.join(lines)


def test_scaffold_records_plan_review_in_work_item_header(tmp_path):
    root = _scaffold(tmp_path, 'code')
    rules = (root / '.bc-agent/AGENTS.md').read_text()
    work_rules = rules.split('## Work items')[1].split('\n## ')[0]
    for value in ('<who, verdict>', 'none: <reason>', 'pending'):
        assert f'`Plan review: {value}`' in work_rules


@pytest.mark.parametrize('archetype', VISIBLE)
def test_agents_lists_stages_and_the_stage_rule(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/AGENTS.md').read_text()
    work = text.split('## Work items')[1].split('\n## ')[0]
    assert '\nStages: now, next, later, unscheduled\n' in work
    flat = ' '.join(work.split())
    assert 'Every open item has a `Stage:` line' in flat
    assert 'python3 .bc-agent/scripts/work_index.py' in flat
    keep = text.split('## Keep it current')[1].split('\n## ')[0]
    for row in ('| Begin agreed work |', '| Finish a step |', '| Finish an item |', '| Drop an item |'):
        line = next(line for line in keep.splitlines() if line.startswith(row))
        assert 'python3 .bc-agent/scripts/work_index.py' in line, row


@pytest.mark.parametrize('archetype', VISIBLE)
def test_status_folders_are_not_called_stages(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    for rel in ('.bc-agent/AGENTS.md', '.bc-agent/conventions/file-layout.md', 'work/README.md'):
        assert 'stage folder' not in (root / rel).read_text(), rel


@pytest.mark.parametrize('archetype', VISIBLE)
def test_work_readme_explains_folders_and_index_runs_on_fresh_scaffold(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    text = (root / 'work/README.md').read_text()
    for name in ('0-ideas.md', '1-drafts/', '1-ready/', '2-active/', '3-done/', '4-dropped/', 'Stages',
                 'python3 .bc-agent/scripts/work_index.py'):
        assert name in text, name
    script = root / '.bc-agent/scripts/work_index.py'
    subprocess.run([sys.executable, str(script), '--check'], check=True, cwd=root)
    item = root / 'work/1-drafts/001-first.md'
    item.write_text('# First\n\nWhy: Start.\nDone when: x.\nStage: next\nBlocked by: nothing\n\n## Steps\n\n- [ ] a\n')
    subprocess.run([sys.executable, str(script)], check=True, cwd=root)
    subprocess.run([sys.executable, str(script), '--check'], check=True, cwd=root)
    assert '| 1 | [001-first](1-drafts/001-first.md) | draft | — | — | Start. | 0/1 |' in (root / 'work/README.md').read_text()


def test_force_keeps_the_projects_work_readme(tmp_path):
    root = _scaffold(tmp_path, 'code')
    (root / 'work/README.md').write_text('mine\n')
    _run(root, 'code', '--force')
    assert (root / 'work/README.md').read_text() == 'mine\n'


def test_upgrade_warns_when_stages_line_missing(tmp_path):
    root = _scaffold(tmp_path, 'code')
    agents = root / '.bc-agent/AGENTS.md'
    agents.write_text('\n'.join(line for line in agents.read_text().split('\n') if not line.startswith('Stages:')))
    assert any('has no `Stages:` line' in note for note in _module().upgrade_notes(root, 'code'))


def test_upgrade_warns_when_work_index_markers_missing(tmp_path):
    root = _scaffold(tmp_path, 'code')
    (root / 'work/README.md').write_text('# Work\n')
    assert 'work/README.md has no work-index markers.' in _module().upgrade_notes(root, 'code')


@pytest.mark.parametrize('archetype', VISIBLE)
def test_validation_page_names_three_test_levels_with_level_3_off(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/conventions/validation.md').read_text()
    for line in ('Level 1', 'Level 2', 'Level 3: off'):
        assert line in text
    level_two = ' '.join(text.split('- Level 2: ', 1)[1].split('- Level 3:', 1)[0].split())
    assert 'evidence is required for logic with a statable rule' in level_two
    assert 'property-based tests are the default' in level_two
    assert "an exhaustive table or the runner's own generator" in level_two.lower()
    assert 'name the invariant and any remaining gap' in level_two
    assert '.hypothesis/' in text and '.gitignore' in text
    # The sync-tool ignore is conditional: a stranger's project is usually in no synced folder.
    assert 'Syncthing-ignored' not in text and 'only when the project sits in a folder a sync tool' in text


@pytest.mark.parametrize('archetype', VISIBLE)
def test_validation_page_level_3_is_off_with_owner_only_on_and_declined_formats(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/conventions/validation.md').read_text()
    assert '- Level 3: off\n' in text
    assert '<!-- Level 3: on — <component path> — <tool> <pinned version> — spec: <spec file> — command: <proof command> -->' in text
    assert '<!-- Level 3 declined: <component>, <YYYY-MM-DD>, <reason> -->' in text


@pytest.mark.parametrize('archetype', VISIBLE)
def test_validation_page_has_owned_stages_with_budgets(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/conventions/validation.md').read_text()
    working = text.split('## While working')[1].split('## Full gate')[0]
    full = text.split('## Full gate')[1].split('## Release')[0]
    assert 'Workers' in working and 'reviewers' in working
    assert 'from observed run times' in working and '60 s' not in working
    assert 'no browser' in working and 'not the full gate' in working
    assert 'scripts/gate' in full and "machine's offload wrapper" in full
    assert 'otherwise run the script directly' in full
    assert 'observed run times' in full and '300 s' not in full
    assert 'Never wrap the gate in `timeout`' in full
    assert 'integrat' in full and 'git rev-parse HEAD^{tree}' in full
    assert 'reviewer reports the gate as pending' in full
    assert 'combines the gate result with the review verdict before landing' in full
    assert 'one full gate at a time' in full.lower()
    assert 'only the failing tests' in full
    assert 'known-flaky list' in full
    assert 'Check required inputs before expensive stages' in full
    assert 'runs independent stages even after one fails' in full
    quick = text.split('## Quick gate')[1].split('## Full gate')[0]
    assert 'scripts/gate quick' in quick and 'only\nwhen it passes' in quick
    assert 'investigate repeated overruns' in full.lower()
    assert 'does not block feature work' in ' '.join(full.split())
    assert '## Release' in text


def test_gate_stub_is_executable_and_fails_until_filled(tmp_path):
    root = _scaffold(tmp_path, 'code')
    gate = root / 'scripts/gate'
    assert os.access(gate, os.X_OK)
    text = gate.read_text()
    commands = [line for line in text.splitlines() if not line.lstrip().startswith('#')]
    assert not any('offload' in line for line in commands)
    result = subprocess.run([str(gate)], cwd=root, capture_output=True, text=True)
    assert result.returncode != 0
    assert 'scripts/gate' in result.stderr


def test_gate_template_reports_every_failed_stage_and_has_quick_mode(tmp_path):
    root = _scaffold(tmp_path, 'code')
    gate = root / 'scripts/gate'
    text = gate.read_text()
    todo = next(line for line in text.splitlines() if line.startswith('stage todo '))
    text = text.replace(todo, "stage first 'schema is invalid' false\nstage second 'checks disagree' false")
    text = text.replace('  : # stage e2e <all browser/e2e tests>', "  stage slow 'output differs' sh -c 'exit 9'")
    gate.write_text(text)
    full = subprocess.run([str(gate)], cwd=root, capture_output=True, text=True)
    assert full.returncode != 0
    assert 'first: schema is invalid (exit 1)' in full.stderr
    assert 'second: checks disagree (exit 1)' in full.stderr
    assert 'slow: output differs (exit 9)' in full.stderr
    quick = subprocess.run([str(gate), 'quick'], cwd=root, capture_output=True, text=True)
    assert quick.returncode != 0
    assert 'first: schema is invalid (exit 1)' in quick.stderr
    assert 'second: checks disagree (exit 1)' in quick.stderr
    assert 'slow' not in quick.stderr


@pytest.fixture
def timed_gate(tmp_path):
    root = _scaffold(tmp_path, 'code')
    subprocess.run(['git', 'init', '-q'], cwd=root, check=True)
    gate = root / 'scripts/gate'
    template = gate.read_text()
    todo = next(line for line in template.splitlines() if line.startswith('stage todo '))

    def run(seconds="$SECONDS", *args, stage="stage proof 'missing test' true", project=root):
        script = template.replace(todo, stage).replace('elapsed=$SECONDS', f'elapsed={seconds}')
        path = project / 'scripts/gate'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(script)
        path.chmod(0o755)
        return subprocess.run([str(path), *args], cwd=project, capture_output=True, text=True)

    return root, root / '.git/gate-last-full-seconds', run


def test_gate_time_seeds_after_full_success(timed_gate):
    root, record, run = timed_gate
    # Ignore only scaffold output, so any new worktree state shows up.
    (root / '.git/info/exclude').write_text(''.join(f'/{name}\n' for name in sorted(_files(root))
                                                if not name.startswith('.git/')))
    result = run(120)
    assert result.returncode == 0
    assert record.read_bytes() == b'120\n'
    assert result.stdout.endswith('Full gate: 120s\nscripts/gate: all stages passed\n')
    assert not result.stderr
    assert not subprocess.check_output(['git', 'status', '--porcelain'], cwd=root)


def test_gate_time_ignores_inherited_seconds(timed_gate, monkeypatch):
    _, record, run = timed_gate
    monkeypatch.setenv('SECONDS', '86400')
    assert run().returncode == 0
    assert 0 <= int(record.read_text()) < 86400


def test_gate_time_warning_requires_both_thresholds(timed_gate):
    _, record, run = timed_gate
    for previous in (0, 8, 239, 240, 241, 487, 700_000_001):
        boundaries = (previous + 60, (5 * previous + 3) // 4)
        for current in sorted({b + d for b in boundaries for d in (-1, 0, 1) if b + d >= 0}):
            record.write_text(f'{previous:09d}\n')
            result = run(current)
            assert result.returncode == 0
            assert f'Full gate: {current}s' in result.stdout
            assert f'Previous full gate: {previous}s' in result.stdout
            assert ('warning' in result.stderr) == (current >= max(boundaries)), (previous, current)
            assert record.read_text() == f'{current}\n'


def test_gate_time_only_successful_full_runs_advance_history(timed_gate):
    root, record, run = timed_gate
    for prior in (None, b'120\n', b'120\n0\n'):
        record.unlink(missing_ok=True)
        if prior is not None:
            record.write_bytes(prior)
        for args, stage, status in [
            (('quick', 'extra'), 'true', 0),
            ((), "stage proof 'missing test' false", 1),
            ((), 'exit 130', 130),
            ((), 'echo "scripts/gate: all stages passed"; exit 0', 0),  # pre-timing gate
        ]:
            result = run(300, *args, stage=stage)
            assert result.returncode == status
            assert 'Full gate:' not in result.stdout and 'Previous' not in result.stdout
            assert 'timing' not in result.stderr and 'warning' not in result.stderr
            assert (record.read_bytes() if record.exists() else None) == prior
        result = run(220, '')
        assert result.returncode == 0 and record.read_bytes() == b'220\n'
        assert ('invalid' in result.stderr) == (prior == b'120\n0\n')
        assert ('warning' in result.stderr) == (prior == b'120\n')
        assert ('Previous' in result.stdout) == (prior == b'120\n')
        assert 'Previous full gate: 220s' in run(120, 'other').stdout
        assert 'warning' in run(220).stderr

    for bad in (b'', b'1', b'+1\n', b'-1\n', b' 1\n', b'1 \n', b'1\r\n', b'1\n!',
                b'0\x001\n', b'1234567890\n', '١\n'.encode(), b'a[$(touch injected)]\n'):
        record.write_bytes(bad)
        result = run(90)
        assert result.returncode == 0 and 'invalid' in result.stderr, bad
        assert 'Previous' not in result.stdout and 'warning' not in result.stderr
        assert record.read_bytes() == b'90\n' and not (root / 'injected').exists()


def test_gate_time_belongs_to_this_clone(timed_gate, tmp_path, monkeypatch):
    root, record, run = timed_gate
    assert run(120).returncode == 0
    for project in (tmp_path / 'not git', root / 'nested'):
        project.mkdir()
        result = run(220, project=project)
        assert result.returncode == 0 and 'Full gate: 220s' in result.stdout
        assert 'timing unavailable' in result.stderr and 'Previous' not in result.stdout
        assert record.read_bytes() == b'120\n'

    linked = tmp_path / 'linked tree'
    subprocess.run(['git', 'worktree', 'add', '--orphan', '-b', 'other', linked], cwd=root, check=True)
    result = run(220, project=linked)
    assert 'Previous full gate: 120s' in result.stdout and 'warning' in result.stderr
    assert record.read_bytes() == b'220\n'
    clone = tmp_path / 'another clone'
    subprocess.run(['git', 'clone', root, clone], check=True)
    monkeypatch.setenv('GIT_DIR', str(root / '.git'))
    monkeypatch.setenv('GIT_WORK_TREE', str(root))
    monkeypatch.setenv('GIT_COMMON_DIR', str(root / '.git'))
    result = run(400, project=clone)
    assert result.returncode == 0 and 'Previous' not in result.stdout and not result.stderr
    assert (clone / '.git' / record.name).read_bytes() == b'400\n'
    assert record.read_bytes() == b'220\n'


def test_gate_time_storage_failures_keep_last_success(timed_gate):
    root, record, run = timed_gate
    assert run(120).returncode == 0
    before = set(record.parent.iterdir())
    for fault in ('head() { return 1; }', 'mktemp() { return 1; }',
                  "trap '' XFSZ; ulimit -f 0", 'mv() { return 1; }'):
        result = run(220, stage=fault)
        assert result.returncode == 0 and 'timing unavailable' in result.stderr, fault
        assert 'Full gate: 220s' in result.stdout
        assert ('Previous full gate: 120s' in result.stdout) == (not fault.startswith('head'))
        assert record.read_bytes() == b'120\n' and set(record.parent.iterdir()) == before
    assert 'Previous full gate: 120s' in run(220).stdout
    record.unlink()
    tracked = root / 'README.md'
    tracked.write_text('120\n')
    record.symlink_to(tracked)
    assert 'timing unavailable' in run(300).stderr
    assert tracked.read_text() == '120\n'


def test_gate_template_rejects_missing_required_inputs_before_stages(tmp_path):
    root = _scaffold(tmp_path, 'code')
    gate = root / 'scripts/gate'
    text = gate.read_text()
    todo = next(line for line in text.splitlines() if line.startswith('stage todo '))
    gate.write_text(text.replace(todo, """require fixture 'missing sample input' test -r sample.txt
stage process 'could not process sample' cat sample.txt"""))

    missing = subprocess.run([str(gate)], cwd=root, capture_output=True, text=True)
    assert missing.returncode != 0
    assert 'fixture: missing sample input (exit 1)' in missing.stderr
    assert '== process' not in missing.stdout

    (root / 'sample.txt').write_text('sample\n')
    ready = subprocess.run([str(gate)], cwd=root, capture_output=True, text=True)
    assert ready.returncode == 0
    assert '== process\nsample\n' in ready.stdout


def test_ci_workflow_runs_gate_on_clean_checkout(tmp_path):
    existing = tmp_path / '.github/workflows/checks.yaml'
    existing.parent.mkdir(parents=True)
    existing.write_text('name: existing')
    _run(tmp_path, 'code')
    assert existing.read_text() == 'name: existing'
    assert "the project's CI" in (tmp_path / 'AGENTS.md').read_text()
    text = (tmp_path / '.github/workflows/gate.yml').read_text()
    assert 'push' in text and 'pull_request' in text
    assert 'actions/checkout' in text
    assert 'run: scripts/gate' in text
    assert (
        '# TODO: add language setup and dependency installation before scripts/gate.\n'
        '      # Reuse existing CI; if none, use project lockfiles and language markers.'
    ) in text


def test_github_hosting_without_ci_needs_explicit_workflow_opt_in(tmp_path):
    for name in ('local-only', 'accepted'):
        root = tmp_path / name
        root.mkdir()
        subprocess.run(['git', 'init', '-q'], cwd=root, check=True)
        subprocess.run(['git', 'remote', 'add', 'origin', 'https://github.com/example/demo.git'],
                       cwd=root, check=True)
        options = ('--add-github-actions',) if name == 'accepted' else ()
        _run(root, 'code', *options)
        assert (root / '.github/workflows/gate.yml').is_file() == bool(options)
        assert ("the project's CI" in (root / 'AGENTS.md').read_text()) == bool(options)


@pytest.mark.parametrize(('marker', 'has_ci'), [
    (None, False),
    ('.github/workflows/README.md', False),
    ('.gitlab-ci.yml', True),
    ('.circleci/config.yml', True),
    ('Jenkinsfile', True),
])
def test_root_agents_blocks_landing_on_red_trunk_ci(tmp_path, marker, has_ci):
    if marker:
        config = tmp_path / marker
        config.parent.mkdir(parents=True, exist_ok=True)
        config.write_text('# Project-owned CI configuration\n')
    _run(tmp_path, 'ops')
    assert not (tmp_path / '.github/workflows/gate.yml').exists()
    if marker:
        assert config.read_text() == '# Project-owned CI configuration\n'
    text = (tmp_path / 'AGENTS.md').read_text()
    assert ("the project's CI" in text) is has_ci
    assert ('red blocks landing anything except the change that makes it green' in text) is has_ci


@pytest.mark.parametrize('archetype', VISIBLE)
def test_scaffold_documents_ready_folders_and_waiting_lines(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    agents = (root / '.bc-agent/AGENTS.md').read_text()
    work = ' '.join(agents.split('## Work items')[1].split('\n## ')[0].split())
    template = (root / '.bc-agent/templates/work-item.md').read_text()
    readme = ' '.join((root / 'work/README.md').read_text().split())
    for text in (work, readme):
        assert '1-drafts/' in text and '1-ready/' in text
    for text in (work, template, readme):
        assert 'Ready for agent: yes' not in text
        assert 'Waiting on owner:' in text
    assert 'Ready for agent:' not in template
    assert 'an explicit grant of choice quoted in the run manifest' in work
    assert 'only for an already-stated recommendation' in work
    assert 'and no `Replanning:`' in work
    assert 'including an eligible recorded delegation' in readme
    assert 'bc-ready-to-done' in work
    assert 'bc-ready-to-done' in readme


@pytest.mark.parametrize('archetype', VISIBLE)
def test_work_item_rules_write_and_remove_held_by_line(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    text = (root / '.bc-agent/AGENTS.md').read_text()
    rule = ' '.join(text[text.index('## Work items'):text.index('## Keep it current')].split())
    assert 'Held by: <tool> <session> since <YYYY-MM-DD HH:MM> <UTC or +HH:MM>' in rule
    keep = text.split('## Keep it current')[1].split('\n## ')[0]
    rows = {row: next(line for line in keep.splitlines() if line.startswith(row))
            for row in ('| Begin agreed work |', '| Stop working on an item |',
                        '| Finish an item |', '| Drop an item |')}
    assert 'add your `Held by:` line' in rows['| Begin agreed work |']
    assert 'remove your `Held by:` line' in rows['| Stop working on an item |']
    assert 'remove the `Held by:` line' in rows['| Finish an item |']
    assert 'remove the `Held by:` line' in rows['| Drop an item |']


@pytest.mark.parametrize('archetype', VISIBLE)
def test_work_item_rules_drop_without_passing_and_finish_only_after_landing(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/AGENTS.md').read_text()
    finish = next(line for line in text.splitlines() if line.startswith('| Finish an item |'))
    drop = next(line for line in text.splitlines() if line.startswith('| Drop an item |'))
    assert 'main branch' in finish and 'full checks passed' in finish and '3-done/' in finish
    assert 'why it was dropped and what remains' in drop and '4-dropped/' in drop
    assert 'Passing checks are not required' in drop


@pytest.mark.parametrize('archetype', VISIBLE)
def test_work_item_rules_record_review_and_gate_lines(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    text = (root / '.bc-agent/AGENTS.md').read_text()
    rule = ' '.join(text[text.index('## Work items'):text.index('## Keep it current')].split())
    assert 'Review: <approved | changes requested> by <reviewer> <YYYY-MM-DD>' in rule
    assert 'Gate: <pass | fail> <command> at <commit> <YYYY-MM-DD>' in rule
    keep = text.split('## Keep it current')[1].split('\n## ')[0]
    row = next(line for line in keep.splitlines() if line.startswith('| Finish a step |'))
    assert '`Review:`' in row and '`Gate:`' in row


@pytest.mark.parametrize('archetype', VISIBLE)
def test_work_item_rules_paste_the_spent_line_when_finishing(tmp_path, archetype):
    root = _scaffold(tmp_path, archetype)
    spent = Path(__file__).resolve().parents[1] / 'body/work_spent.py'
    assert (root / '.bc-agent/scripts/work_spent.py').read_bytes() == spent.read_bytes()
    text = (root / '.bc-agent/AGENTS.md').read_text()
    rule = ' '.join(text[text.index('## Work items'):text.index('## Keep it current')].split())
    assert 'python3 .bc-agent/scripts/work_spent.py <item-name>' in rule and 'last line of `## Outcome`' in rule
    keep = text.split('## Keep it current')[1].split('\n## ')[0]
    row = next(line for line in keep.splitlines() if line.startswith('| Finish an item |'))
    assert 'record spend as described under Work items' in row
    assert 'when the script is present' in rule
    assert 'If it prints `Spent: not measured` or the script is absent, omit the line' in rule
    assert 'never guess' in rule


@pytest.mark.parametrize('archetype', VISIBLE)
@pytest.mark.parametrize('extra', [(), ('--force',)], ids=('normal', 'force'))
def test_scaffold_rerun_does_not_restore_removed_work_spent_script(tmp_path, archetype, extra):
    root = _scaffold(tmp_path, archetype)
    script = root / '.bc-agent/scripts/work_spent.py'
    script.unlink()
    _run(root, archetype, *extra)
    assert not script.exists()


@pytest.mark.parametrize('archetype', VISIBLE)
def test_agents_states_role_lookup_and_worktree_numbering_once(tmp_path, archetype):
    text = (_scaffold(tmp_path, archetype) / '.bc-agent/AGENTS.md').read_text()
    flat = ' '.join(text.split())
    lookup = ' '.join(_module().ROLE_LOOKUP_RULE.split())
    numbering = ' '.join(_module().WORKTREE_NUMBERING_RULE.split())
    assert flat.count(lookup) == 1 and flat.index(lookup) < flat.index('## Work items')
    for meaning in ('name project files by role', 'naming, numbering and template',
                    'no row', '`docs/glossary.md`', '`docs/adr/`', 'Why:'):
        assert meaning in lookup, meaning
    assert flat.count(numbering) == 1 and flat.index('## Work items') < flat.index(numbering)
    assert 'Working in a git worktree, add a line' not in flat
    for meaning in ('main checkout', '--git-common-dir', 'even when the owner names',
                    'one line to `work/0-ideas.md`', "owner's choice and its reason",
                    'still to be numbered', 'until the item exists', 'Why:', 'separate clones', 'at merge'):
        assert meaning in numbering, meaning


@pytest.mark.parametrize('archetype', VISIBLE)
def test_rerun_keeps_existing_root_glossary(tmp_path, archetype):
    (tmp_path / 'glossary.md').write_text('my terms\n')
    _run(tmp_path, archetype)
    out = _run(tmp_path, archetype)
    assert "--move-glossary" in out
    assert (tmp_path / 'glossary.md').read_text() == 'my terms\n'
    assert not (tmp_path / 'docs/glossary.md').exists()
    agents = (tmp_path / '.bc-agent/AGENTS.md').read_text()
    assert "`docs/glossary.md` for the glossary" in agents
    assert _module().parse_where_things_go(agents)['glossary'] == 'glossary.md'
    if archetype == 'hybrid':
        assert '`../glossary.md`' in (tmp_path / '.bc-agent/references/teach-skill.md').read_text()
        assert 'not the explicit v1 teach adapter' not in out


@pytest.mark.parametrize('source', [False, True])
@pytest.mark.parametrize('destination', [False, True])
def test_move_glossary_only_from_root_to_empty_destination(tmp_path, source, destination):
    old, new = tmp_path / 'glossary.md', tmp_path / 'docs/glossary.md'
    if source:
        old.write_text('terms')
    if destination:
        new.parent.mkdir()
        new.write_text('other')
    cmd = [sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--move-glossary']
    subprocess.run([*cmd, '--dry-run'], capture_output=True)
    assert old.exists() == source and new.exists() == destination
    result = subprocess.run(cmd, capture_output=True, text=True)
    if source and not destination:
        assert result.returncode == 0 and not old.exists()
        assert new.read_text() == 'terms'
        assert subprocess.run(cmd).returncode != 0
        assert new.read_text() == 'terms'
    else:
        assert result.returncode != 0 and 'ERROR' in result.stdout
        assert (old.read_text() if old.exists() else None) == ('terms' if source else None)
        assert (new.read_text() if new.exists() else None) == ('other' if destination else None)


def test_move_glossary_updates_role_and_tracked_links(tmp_path):
    subprocess.run(['git', 'init', '-q'], cwd=tmp_path, check=True)
    (tmp_path / 'glossary.md').write_text('terms')
    _run(tmp_path, 'hybrid')
    guide = tmp_path / 'docs/guide.md'
    guide.write_text('[terms](../glossary.md#term) `[example](../glossary.md)`')
    subprocess.run(['git', 'add', '.'], cwd=tmp_path, check=True)
    untouched = tmp_path / 'local.md'
    untouched.write_text('[terms](glossary.md)')
    subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--move-glossary'], check=True)
    subprocess.run(['git', 'ls-files', '--error-unmatch', 'docs/glossary.md'], cwd=tmp_path, check=True)
    assert guide.read_text() == '[terms](glossary.md#term) `[example](../glossary.md)`'
    assert untouched.read_text() == '[terms](glossary.md)'
    agents = (tmp_path / '.bc-agent/AGENTS.md').read_text()
    assert _module().parse_where_things_go(agents)['glossary'] == 'docs/glossary.md'
    assert '`../docs/glossary.md`' in (tmp_path / '.bc-agent/references/teach-skill.md').read_text()
    assert '--move-glossary' not in _run(tmp_path, 'hybrid')


def test_repair_work_layout_only_restores_missing_instructions(tmp_path):
    command = [sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--repair-work-layout']
    agents = tmp_path / '.bc-agent/AGENTS.md'
    agents.parent.mkdir()
    (tmp_path / 'AGENTS.md').write_text('Local rules\n')
    work = tmp_path / 'work'
    (work / '1-drafts').mkdir(parents=True)
    (work / '1-ready').mkdir()
    (work / 'README.md').write_text('<!-- work-index:start -->\n<!-- work-index:end -->\n')

    def snapshot():
        return {p.relative_to(tmp_path): p.read_bytes() if p.is_file() else None
                for p in tmp_path.rglob('*')}

    before = snapshot()
    preview = subprocess.run([*command, '--dry-run'], check=True, capture_output=True, text=True)
    assert 'MIGRATIONS.md#indexed-work-entry' in preview.stdout
    assert snapshot() == before
    subprocess.run(command, check=True)
    assert '## Where things go\n' in agents.read_text()
    assert '| work-ready | `work/1-ready/` |' in agents.read_text()
    assert snapshot() == {**before, Path('.bc-agent/AGENTS.md'): agents.read_bytes()}
    agents.write_text(agents.read_text() + 'Local amendments\n')
    repaired = snapshot()
    subprocess.run(command, check=True)
    assert snapshot() == repaired


@pytest.mark.parametrize('defect', [
    '1-drafts', '1-ready', '1-planned', 'unmarked', 'reversed', 'symlink', 'custom', 'vault-file',
])
def test_repair_work_layout_refuses_unsafe_targets(tmp_path, defect):
    work = tmp_path / 'work'
    work.mkdir()
    for folder in ('1-drafts', '1-ready'):
        if folder != defect:
            (work / folder).mkdir()
    if defect == '1-planned':
        (work / defect).mkdir()
    index = '<!-- work-index:start -->\n<!-- work-index:end -->\n'
    if defect == 'reversed':
        index = '<!-- work-index:end -->\n' + index
    (work / 'README.md').write_text('Notes' if defect == 'unmarked' else index)
    vault = tmp_path / '.bc-agent'
    if defect == 'symlink':
        vault.symlink_to(work, target_is_directory=True)
    elif defect == 'vault-file':
        vault.write_text('Not a directory')
    else:
        vault.mkdir()
    agents = vault / 'AGENTS.md'
    if defect == 'custom':
        agents.write_text('Local rules')
    result = subprocess.run([sys.executable, str(SCAFFOLD), '--root', str(tmp_path), '--repair-work-layout'],
                            capture_output=True, text=True)
    assert result.returncode == 1 and 'ERROR:' in result.stdout
    if defect == 'custom':
        assert agents.read_text() == 'Local rules'
    else:
        assert not agents.exists()


@pytest.mark.parametrize('kind', ['learning', 'knowledge', 'code', 'ops', 'hybrid', 'hybrid-root'])
def test_fresh_setup_needs_no_checkout(tmp_path, kind):
    if kind == 'hybrid-root':
        (tmp_path / 'glossary.md').write_text('terms')
    _run(tmp_path, kind.removesuffix('-root'))
    for rel in _files(tmp_path):
        text = (tmp_path / rel).read_text()
        assert '<agent-concepts>' not in text, rel
        assert '$AGENT_CONCEPTS' not in re.sub(r'\$\{AGENT_CONCEPTS:\+[^}]*}', '', text), rel


FROZEN = Path(__file__).parent / 'fixtures/before-installed-paths'
ADAPTER = '.bc-agent/references/teach-skill.md'
PLANNING = '.bc-agent/conventions/planning-workflow.md'


@pytest.mark.parametrize('kind', ['learning', 'hybrid', 'hybrid-root'])
def test_adapter_compatibility(tmp_path, kind):
    archetype = kind.removesuffix('-root')
    if kind == 'hybrid-root':
        (tmp_path / 'glossary.md').write_text('terms')
    _run(tmp_path, archetype)
    page = tmp_path / ADAPTER
    old, new = (FROZEN / f'{kind}.txt').read_bytes(), page.read_bytes()
    assert old.replace(*INSTALLED_PATHS[0]) == new
    for text, valid in [(old, True), (new, True), (b'!' + new, False),
                        (new.replace(b'| Mission |', b'| Missions |'), False)]:
        page.write_bytes(text)
        assert ('not the explicit v1 teach adapter' in _run(tmp_path, archetype)) == (not valid)
        assert page.read_bytes() == text


@pytest.mark.parametrize('version', ['old', 'new'])
def test_move_glossary_preserves_adapter_version(tmp_path, version):
    (tmp_path / 'glossary.md').write_text('terms')
    _run(tmp_path, 'hybrid')
    page = tmp_path / ADAPTER
    if version == 'old':
        page.write_bytes((FROZEN / 'hybrid-root.txt').read_bytes())
        expected = (FROZEN / 'hybrid.txt').read_bytes()
    else:
        expected = (_scaffold(tmp_path, 'hybrid') / ADAPTER).read_bytes()
    before = _snapshot(tmp_path)
    _run(tmp_path, 'hybrid', '--move-glossary', '--dry-run')
    assert _snapshot(tmp_path) == before
    _run(tmp_path, 'hybrid', '--move-glossary')
    assert page.read_bytes() == expected
    assert 'not the explicit v1 teach adapter' not in _run(tmp_path, 'hybrid')


@pytest.mark.parametrize('kind, earlier', [('learning', False), ('knowledge', False),
                                          *((k, e) for k in VISIBLE for e in (False, True))])
@pytest.mark.parametrize('state', ['missing', 'old', 'new', 'edited'])
@pytest.mark.parametrize('force', [False, True])
def test_rerun_project_pages(tmp_path, kind, earlier, state, force):
    fresh = _scaffold(tmp_path, kind)
    root = tmp_path / 'project'
    root.mkdir()
    pages = ['.bc-agent/references/agent-skills.md']
    if kind in ('learning', 'hybrid'):
        pages += [ADAPTER, '.bc-agent/learning/plan.md', '.bc-agent/learning/review.md',
                  '.bc-agent/references/teach-resources.md']
    if kind not in VISIBLE:
        pages.append(PLANNING)
    generated = {rel: (fresh / rel).read_bytes() for rel in pages}
    if earlier:
        pages.append(PLANNING)
        generated[PLANNING] = (_scaffold(tmp_path, 'learning') / PLANNING).read_bytes()
        _write(root, {'.bc-agent/tasks/active.md': 'earlier layout\n'})
    original = {}
    if state != 'missing':
        for rel in pages:
            data = generated[rel]
            if state == 'old':
                for previous, installed in INSTALLED_PATHS:
                    data = data.replace(installed, previous)
                assert data != generated[rel]
            elif state == 'edited':
                data += b'Local work\n'
            original[rel] = data
            (root / rel).parent.mkdir(exist_ok=True, parents=True)
            (root / rel).write_bytes(data)
    flags = ['--force'] if force else []
    if earlier:
        before = _snapshot(root)
        result = _raw(root, kind, *flags)
        assert result.returncode == 1 and 'nothing was written' in result.stdout
        assert _snapshot(root) == before
        flags.append('--allow-earlier-layout')
    _run(root, kind, *flags)
    if kind in VISIBLE:
        page = root / PLANNING
        assert (page.read_bytes() if page.exists() else None) == original.get(PLANNING)
    for rel in pages:
        if earlier and rel == PLANNING:
            continue
        expected = original if original and not force else generated
        assert (root / rel).read_bytes() == expected[rel]
