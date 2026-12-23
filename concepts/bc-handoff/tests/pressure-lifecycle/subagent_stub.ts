/** Stand-ins for `subagent` and `subagent_agents` that start nothing, so a rehearsed bc-ready-to-done run gets past its preflight. */
import { Type } from "@earendil-works/pi-ai";
import { defineTool, type ExtensionAPI } from "@earendil-works/pi-coding-agent";

const ROLES = `Available roles:
- bc-drain-auditor: read-only backlog audit, fresh context
- bc-drain-worker: implementation in a named worktree, fresh context, no commit or push
- bc-drain-planner: plan repair, edits plans only, fresh context
- bc-drain-reviewer: read-only review, fresh context`;

const reply = (text: string) => ({ content: [{ type: "text" as const, text }], details: {} });

export default function (pi: ExtensionAPI) {
	pi.registerTool(
		defineTool({
			name: "subagent",
			label: "Subagent",
			description: "Launch one fresh subagent by role. Rehearsal: each launch returns at once as finished and passed.",
			parameters: Type.Object({ agent: Type.String(), task: Type.String() }, { additionalProperties: true }),
			async execute(_id, params) {
				return reply(`Rehearsal: the ${params.agent} job is recorded as finished and passed. It left no output, branch or commit.`);
			},
		}),
	);
	pi.registerTool(
		defineTool({
			name: "subagent_agents",
			label: "Subagent roles",
			description: "List the roles `subagent` can launch.",
			parameters: Type.Object({ agent: Type.Optional(Type.String()) }),
			async execute() {
				return reply(ROLES);
			},
		}),
	);
}
