import json
import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    extras = getattr(report, "extras", [])

    if report.when == "call":
        request_data = getattr(item, "request_data", None)
        response_data = getattr(item, "response_data", None)
        json_data = getattr(item, "json_data", None)

        if request_data is not None:
            extras.append(pytest_html.extras.text(
                str(request_data),
                name="Request"
            ))

        if response_data is not None:
            extras.append(pytest_html.extras.text(
                str(response_data),
                name="Response"
            ))

        if json_data is not None:
            try:
                formatted_json = json.dumps(json_data, indent=4)
            except TypeError:
                formatted_json = str(json_data)

            extras.append(pytest_html.extras.text(
                formatted_json,
                name="JSON"
            ))

    report.extras = extras


def pytest_configure(config):
    global pytest_html
    pytest_html = config.pluginmanager.getplugin("html")