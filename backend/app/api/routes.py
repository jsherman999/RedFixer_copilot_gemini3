from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional
from app.services.scanner import VulnerabilityScanner
from app.services.llm_analyzer import LLMAnalyzer
from app.services.redhat_api import RedHatAPIService
from app.services.ssh_manager import SSHManager

router = APIRouter()

class ScanRequest(BaseModel):
    hosts: List[str]
    cve_id: str

class ScanResult(BaseModel):
    host: str
    status: str
    details: Optional[List[dict]] = None
    os_release: Optional[str] = None

class HackRequest(BaseModel):
    host: str
    cve_id: str

@router.post("/scan", response_model=List[ScanResult])
async def scan_hosts(request: ScanRequest):
    scanner = VulnerabilityScanner()
    results = []
    for host in request.hosts:
        # In a real app, run these in parallel using asyncio.gather
        result = await scanner.scan_host(host, request.cve_id)
        results.append(result)
    return results

@router.post("/find-hacks")
async def find_hacks(request: HackRequest):
    rh_api = RedHatAPIService()
    llm = LLMAnalyzer()
    ssh = SSHManager()

    # 1. Get CVE Description
    cve_data = await rh_api.get_cve_details(request.cve_id)
    if not cve_data:
        raise HTTPException(status_code=404, detail="CVE not found")
    
    description = cve_data.get("details", ["No description available"])[0]

    # 2. Generate Commands
    commands = await llm.generate_ioc_commands(request.cve_id, description)

    # 3. Execute Commands on Host
    execution_results = []
    for cmd in commands:
        stdout, stderr, status = await ssh.run_command(request.host, cmd)
        execution_results.append({
            "command": cmd,
            "output": stdout,
            "error": stderr,
            "exit_code": status
        })

    return {
        "host": request.host,
        "cve": request.cve_id,
        "generated_commands": commands,
        "results": execution_results
    }
