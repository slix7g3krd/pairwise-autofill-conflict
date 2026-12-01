import pytest
import web.autofill as mod

CASES = [
    ("af_field_semantic", (1,)),
    ("af_hydration_ready", (1,)),
    ("af_save_on_success", (1,)),
    ("af_form_scope", (1,)),
    ("af_focus_scroll", (1,)),
    ("af_user_edit_priority", (1,)),
    ("load_autofill", (1,)),
    ("build_autofill", (1,)),
    ("render_autofill", (1,)),
    ("validate_autofill", (1,)),
    ("metrics_autofill", (1,)),
    ("audit_autofill", (1,)),
    ("fallback_autofill", (1,)),
    ("determinism_autofill", (1,)),
    ("replay_autofill", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
