from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

app = FastAPI(title="OmniGuard 360 Target Portal")


@app.get("/api/health")
async def healthy_api():
    return JSONResponse(status_code=200, content={"status": "operational", "version": "3.6.0"})


@app.get("/broken-portal", response_class=HTMLResponse)
async def broken_portal():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Broken Enterprise Portal</title>
        <style>
            body { font-family: Arial, sans-serif; padding: 20px; }
            /* Pillar 2 Violation: Hiding keyboard focus indicator */
            button:focus, input:focus { outline: none !important; }
            .btn { padding: 10px 16px; background: #cc0000; color: white; border: none; }
        </style>
    </head>
    <body>
        <!-- Pillar 3 Violation: Missing alt attribute on image -->
        <img src="https://via.placeholder.com/150" />

        <h1>System Dashboard</h1>

        <!-- Pillar 3 Violation: Input without label or aria-label -->
        <input type="text" placeholder="Enter Spare Part ID" />

        <!-- Pillar 2 & 3 Violation: Non-semantic div acting as button (not keyboard focusable) -->
        <div class="btn" onclick="alert('Submitted')">Submit Order</div>

        <!-- Pillar 2 Violation: Button with outline:none -->
        <button class="btn" id="ghost-btn">Sync Inventory</button>

        <script>
            // Pillar 1 Violation: Uncaught Console Error
            console.error("CRITICAL: Failed to initialize telemetry module!");

            // Pillar 1 Violation: Failing 404 API request
            fetch('/api/non-existent-endpoint');
        </script>
    </body>
    </html>
    """


@app.get("/compliant-portal", response_class=HTMLResponse)
async def compliant_portal():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Compliant Enterprise Portal</title>
        <style>
            body { font-family: Arial, sans-serif; padding: 20px; background: #0d1117; color: #f0f6fc; }
            button:focus, input:focus { outline: 3px solid #00ff88; outline-offset: 2px; }
            .btn { padding: 10px 16px; background: #00ff88; color: #000; font-weight: bold; border: none; cursor: pointer; }
        </style>
    </head>
    <body>
        <header>
            <img src="https://via.placeholder.com/150" alt="Thirumala Enterprises Inventory Logo" />
            <h1>Enterprise Spare Parts Portal</h1>
        </header>

        <main>
            <label for="part-id">Spare Part ID:</label>
            <input id="part-id" type="text" placeholder="e.g., SAM-OLED-01" />

            <button type="button" class="btn" id="submit-btn">Submit Order</button>
            <button type="button" class="btn" id="sync-btn">Sync Inventory</button>
        </main>

        <script>
            fetch('/api/health');
        </script>
    </body>
    </html>
    """