"""Settings every test in this repository shares."""
try:
    from hypothesis import settings
except ImportError:  # only the tests that use Hypothesis need it
    pass
else:
    # Its 200 ms limit per example measures how busy the machine is: the tests
    # here read files and start processes, and failed on it when tests ran in parallel.
    settings.register_profile('agent-concepts', deadline=None)
    settings.load_profile('agent-concepts')
