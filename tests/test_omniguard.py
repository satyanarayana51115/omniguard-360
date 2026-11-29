import pytest
from auditor.omni_engine import run_omniguard_audit

BASE_URL = "http://127.0.0.1:8000"


@pytest.mark.asyncio
async def test_broken_portal_catches_all_three_pillars():
    """
    Verifies that OmniGuard 360 detects Functional, Keyboard, and Screen-Reader
    violations simultaneously on /broken-portal.
    """
    report = await run_omniguard_audit(f"{BASE_URL}/broken-portal")

    assert report["status"] == "FAIL"
    assert report["health_score"] < 50
    assert report["total_violations"] >= 5

    # Pillar 1: Functional & Network Health
    p1 = report["pillars"]["1_functional_health"]
    assert p1["passed"] is False
    assert len(p1["console_errors"]) >= 1
    assert len(p1["network_failures"]) >= 1

    # Pillar 2: Keyboard-Only Navigation
    p2 = report["pillars"]["2_keyboard_navigation"]
    assert p2["passed"] is False
    assert len(p2["violations"]) >= 1

    # Pillar 3: Screen-Reader & ARIA Semantics
    p3 = report["pillars"]["3_screen_reader_semantics"]
    assert p3["passed"] is False
    assert len(p3["violations"]) >= 3


@pytest.mark.asyncio
async def test_compliant_portal_achieves_perfect_360_score():
    """
    Verifies that /compliant-portal passes all 3 audit pillars with 100/100 health score.
    """
    report = await run_omniguard_audit(f"{BASE_URL}/compliant-portal")

    assert report["status"] == "PASS"
    assert report["health_score"] == 100
    assert report["total_violations"] == 0
    assert report["pillars"]["1_functional_health"]["passed"] is True
    assert report["pillars"]["2_keyboard_navigation"]["passed"] is True
    assert report["pillars"]["3_screen_reader_semantics"]["passed"] is True