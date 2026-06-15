from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Simple Hazard Tracker")

# Simple state interface model
class Hazard(BaseModel):
    id: int
    title: str
    description: str
    location: str
    severity: str

# In-memory mock database of hazards
hazards_db: List[Hazard] = [
    Hazard(
        id=1, 
        title="Frayed electrical cord", 
        description="Extension cord near bench 3 is frayed", 
        location="Assembly Line A", 
        severity="High"
    ),
    Hazard(
        id=2, 
        title="Oil spill on floor", 
        description="Hydraulic fluid leaking on pathway", 
        location="Warehouse Block B", 
        severity="Medium"
    )
]

@app.get("/", response_class=HTMLResponse)
def read_root():
    # Build a dynamically populated list of hazards using clean HTML/Tailwind loops
    hazard_rows = ""
    for h in hazards_db:
        # Determine aesthetic badge color schemes based on hazard gravity
        severity_color = "bg-green-150 text-green-700 border border-green-200"
        if h.severity == "High":
            severity_color = "bg-orange-50 text-orange-700 border border-orange-200"
        elif h.severity == "Critical":
            severity_color = "bg-red-50 text-red-700 border border-red-200"
        elif h.severity == "Medium":
            severity_color = "bg-yellow-50 text-yellow-750 border border-yellow-200"

        hazard_rows += f"""
        <tr class="border-b border-slate-100 hover:bg-slate-50/70 transition">
            <td class="px-6 py-4 font-mono font-bold text-xs text-blue-600">HAZ-00{h.id}</td>
            <td class="px-6 py-4 font-semibold text-slate-800 text-sm">{h.title}</td>
            <td class="px-6 py-4 text-xs text-slate-500 leading-normal">{h.description}</td>
            <td class="px-6 py-4 text-xs text-slate-400 font-mono">{h.location}</td>
            <td class="px-6 py-4">
                <span class="inline-flex items-center px-2.5 py-0.5 rounded text-[10px] font-bold uppercase tracking-wider {severity_color}">
                    {h.severity}
                </span>
            </td>
        </tr>
        """

    # Primary layout interface
    html_content = f"""
    <!DOCTYPE html>
    <html class="h-full bg-slate-50">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Hazard Tracker Dashboard</title>
        <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
    </head>
    <body class="h-full font-sans antialiased text-slate-800">
        <div class="min-h-full">
            <!-- Navigation -->
            <nav class="bg-white border-b border-slate-200">
                <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
                    <div class="flex h-14 justify-between items-center">
                        <div class="flex items-center gap-3">
                            <span class="p-2 bg-blue-600 text-white rounded flex items-center justify-center shadow-sm">
                                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"></path></svg>
                            </span>
                            <span class="text-base font-bold tracking-tight text-slate-900">Hazard Tracker</span>
                            <span class="px-1.5 py-0.5 bg-slate-100 text-slate-500 rounded text-[9px] font-bold uppercase tracking-wider ml-2 border border-slate-200">FastAPI</span>
                        </div>
                    </div>
                </div>
            </nav>

            <main class="py-8">
                <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
                    <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
                        
                        <!-- Form Section -->
                        <div class="bg-white p-6 rounded-xl border border-slate-200 shadow-xs h-fit">
                            <h2 class="text-base font-bold text-slate-800 mb-4">Report Dynamic Hazard</h2>
                            <form action="/report" method="POST" class="space-y-4">
                                <div>
                                    <label class="block text-[10px] font-bold text-slate-400 uppercase tracking-widest mb-1">Title</label>
                                    <input type="text" name="title" required class="w-full text-xs p-2.5 border border-slate-200 rounded-lg focus:outline-none focus:ring-4 focus:ring-blue-100 focus:border-blue-500 transition" placeholder="e.g. Loose handrail">
                                </div>
                                <div>
                                    <label class="block text-[10px] font-bold text-slate-400 uppercase tracking-widest mb-1">Description</label>
                                    <textarea name="description" required rows="3" class="w-full text-xs p-2.5 border border-slate-200 rounded-lg focus:outline-none focus:ring-4 focus:ring-blue-100 focus:border-blue-500 transition placeholder-slate-400" placeholder="Provide complete observations..."></textarea>
                                </div>
                                <div>
                                    <label class="block text-[10px] font-bold text-slate-400 uppercase tracking-widest mb-1">Location</label>
                                    <input type="text" name="location" required class="w-full text-xs p-2.5 border border-slate-200 rounded-lg focus:outline-none focus:ring-4 focus:ring-blue-100 focus:border-blue-500 transition" placeholder="e.g. Loading Dock C">
                                </div>
                                <div>
                                    <label class="block text-[10px] font-bold text-slate-400 uppercase tracking-widest mb-1">Severity Rating</label>
                                    <select name="severity" class="w-full text-xs p-2.5 border border-slate-200 rounded-lg bg-white focus:outline-none focus:ring-4 focus:ring-blue-100 focus:border-blue-500 transition">
                                        <option value="Low">Low</option>
                                        <option value="Medium">Medium</option>
                                        <option value="High">High</option>
                                        <option value="Critical">Critical</option>
                                    </select>
                                </div>
                                <button type="submit" class="w-full py-2.5 bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs uppercase tracking-wider rounded transition cursor-pointer shadow-sm">
                                    Log Hazard Entry
                                </button>
                            </form>
                        </div>

                        <!-- Registry Grid/Table List -->
                        <div class="md:col-span-2 bg-white rounded-xl border border-slate-200 shadow-xs flex flex-col justify-between overflow-hidden">
                            <div class="p-4 border-b border-slate-100 flex items-center justify-between bg-slate-50/50">
                                <h3 class="font-bold text-slate-800 text-sm">Active HSE Registry</h3>
                                <div class="w-2 h-2 rounded-full bg-green-500 animate-pulse"></div>
                            </div>
                            <div class="overflow-x-auto">
                                <table class="w-full text-left border-collapse">
                                    <thead class="bg-slate-50 border-b border-slate-100">
                                        <tr>
                                            <th class="px-6 py-3.5 text-[10px] font-bold text-slate-400 uppercase tracking-wider">ID</th>
                                            <th class="px-6 py-3.5 text-[10px] font-bold text-slate-400 uppercase tracking-wider">Requirement</th>
                                            <th class="px-6 py-3.5 text-[10px] font-bold text-slate-400 uppercase tracking-wider">Description</th>
                                            <th class="px-6 py-3.5 text-[10px] font-bold text-slate-400 uppercase tracking-wider">Location</th>
                                            <th class="px-6 py-3.5 text-[10px] font-bold text-slate-400 uppercase tracking-wider">Severity</th>
                                        </tr>
                                    </thead>
                                    <tbody class="divide-y divide-slate-100 font-medium">
                                        {hazard_rows}
                                    </tbody>
                                </table>
                            </div>
                        </div>

                    </div>
                </div>
            </main>
        </div>
    </body>
    </html>
    """
    return html_content

@app.post("/report")
def report_hazard(
    title: str = Form(...), 
    description: str = Form(...), 
    location: str = Form(...), 
    severity: str = Form(...)
):
    new_id = len(hazards_db) + 1
    hazard = Hazard(id=new_id, title=title, description=description, location=location, severity=severity)
    hazards_db.append(hazard)
    return HTMLResponse(content="""
        <script>
            window.location.href = "/";
        </script>
    """)