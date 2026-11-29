import asyncio
from typing import Dict, Any, List
from playwright.async_api import async_playwright


async def run_omniguard_audit(target_url: str) -> Dict[str, Any]:
    """
    Executes a 3-in-1 OmniGuard 360 Audit in a single Async Playwright session:
    1. Functional & Network Health (Console errors, HTTP 4xx/5xx failures)
    2. Keyboard-Only Navigation (Tab reachability, Focus ring visibility, Focus traps)
    3. Screen-Reader & ARIA Semantics (Missing alt tags, unlabeled inputs, fake div buttons)
    """
    console_errors: List[str] = []
    network_failures: List[str] = []
    keyboard_violations: List[str] = []
    semantic_violations: List[str] = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(viewport={"width": 1280, "height": 800})
        page = await context.new_page()

        # --- PILLAR 1 LISTENERS: Functional & Network Telemetry ---
        page.on(
            "console",
            lambda msg: console_errors.append(msg.text) if msg.type == "error" else None,
        )
        page.on(
            "response",
            lambda res: network_failures.append(f"{res.status} -> {res.url}")
            if res.status >= 400
            else None,
        )

        # Navigate and wait for network activity to settle
        await page.goto(target_url, wait_until="networkidle", timeout=15000)

        # --- PILLAR 2 AUDIT: Keyboard-Only Navigation ---
        # Check HTML lang attribute
        html_lang = await page.evaluate("document.documentElement.getAttribute('lang')")
        if not html_lang:
            semantic_violations.append("Document <html> is missing a 'lang' attribute for screen readers.")

        # Simulate Tab key presses across interactive elements
        visited_tags = []
        for step in range(10):
            await page.keyboard.press("Tab")
            focus_info = await page.evaluate(
                """() => {
                    const el = document.activeElement;
                    if (!el || el === document.body) return null;
                    const style = window.getComputedStyle(el);
                    return {
                        tag: el.tagName.toLowerCase(),
                        id: el.id || el.innerText.slice(0, 20) || 'unnamed',
                        outlineStyle: style.outlineStyle,
                        outlineWidth: style.outlineWidth
                    };
                }"""
            )
            if not focus_info:
                break

            visited_tags.append(focus_info["id"])

            # Verify visible focus ring
            if focus_info["outlineStyle"] == "none" or focus_info["outlineWidth"] == "0px":
                msg = f"Invisible focus ring on <{focus_info['tag']}> ('{focus_info['id']}')"
                if msg not in keyboard_violations:
                    keyboard_violations.append(msg)

        # Detect Focus Trap (stuck on same element across 4+ consecutive Tabs)
        if len(visited_tags) >= 4 and len(set(visited_tags[-4:])) == 1:
            keyboard_violations.append(f"Keyboard Focus Trap detected on element: {visited_tags[-1]}")

        # --- PILLAR 3 AUDIT: Screen-Reader & ARIA Semantics ---
        dom_audit = await page.evaluate(
            """() => {
                const issues = [];

                // 1. Images missing alt attribute
                document.querySelectorAll('img').forEach((img, idx) => {
                    if (!img.hasAttribute('alt')) {
                        issues.push(`Image #${idx + 1} is missing an 'alt' attribute.`);
                    }
                });

                // 2. Inputs without associated <label> or aria-label
                document.querySelectorAll('input, select, textarea').forEach((inp, idx) => {
                    const id = inp.id;
                    const hasLabel = id && document.querySelector(`label[for="${id}"]`);
                    const hasAria = inp.hasAttribute('aria-label') || inp.hasAttribute('aria-labelledby');
                    if (!hasLabel && !hasAria) {
                        issues.push(`Form input #${idx + 1} (${inp.placeholder || inp.type}) lacks a <label> or aria-label.`);
                    }
                });

                // 3. Non-semantic clickable <div> or <span> lacking role/tabindex
                document.querySelectorAll('div[onclick], span[onclick]').forEach((el) => {
                    if (!el.hasAttribute('tabindex') || el.getAttribute('role') !== 'button') {
                        issues.push(`Non-semantic <${el.tagName.toLowerCase()}> ('${el.innerText.trim()}') uses onclick without role="button" and tabindex="0".`);
                    }
                });

                return issues;
            }"""
        )
        semantic_violations.extend(dom_audit)

        await browser.close()

    pillar_1_issues = console_errors + network_failures
    total_violations = len(pillar_1_issues) + len(keyboard_violations) + len(semantic_violations)

    # Calculate 360-degree Health Score (100 max, deduct 15 per violation, floor at 0)
    health_score = max(0, 100 - (total_violations * 15))

    return {
        "target_url": target_url,
        "health_score": health_score,
        "status": "PASS" if total_violations == 0 else "FAIL",
        "total_violations": total_violations,
        "pillars": {
            "1_functional_health": {
                "passed": len(pillar_1_issues) == 0,
                "console_errors": console_errors,
                "network_failures": network_failures,
            },
            "2_keyboard_navigation": {
                "passed": len(keyboard_violations) == 0,
                "violations": keyboard_violations,
            },
            "3_screen_reader_semantics": {
                "passed": len(semantic_violations) == 0,
                "violations": semantic_violations,
            },
        },
    }


if __name__ == "__main__":
    import json
    result = asyncio.run(run_omniguard_audit("http://127.0.0.1:8000/broken-portal"))
    print(json.dumps(result, indent=2))