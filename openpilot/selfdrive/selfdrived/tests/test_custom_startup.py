from openpilot.selfdrive.selfdrived.events import AlertStatus, startup_master_alert


def test_custom_startup_identifies_branch_without_warning(monkeypatch):
  monkeypatch.delenv("REPLAY", raising=False)
  monkeypatch.setattr("openpilot.selfdrive.selfdrived.events.get_short_branch", lambda: "snithpilot")

  alert = startup_master_alert(None, None, None, False, 0, None)

  assert alert.alert_text_1 == "Be ready to take over at any time"
  assert alert.alert_text_2 == "Custom build: snithpilot"
  assert alert.alert_status == AlertStatus.normal
