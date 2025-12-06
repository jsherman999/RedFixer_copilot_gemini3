from typing import List, Dict, Any
from app.services.redhat_api import RedHatAPIService
from app.services.ssh_manager import SSHManager
import re

class VulnerabilityScanner:
    def __init__(self):
        self.rh_api = RedHatAPIService()
        self.ssh = SSHManager()

    async def scan_host(self, host: str, cve_id: str) -> Dict[str, Any]:
        """
        Scans a host for a specific CVE.
        """
        # 1. Get CVE Details
        cve_data = await self.rh_api.get_cve_details(cve_id)
        if not cve_data:
            return {"host": host, "status": "error", "message": "CVE not found"}

        # 2. Get Installed Packages
        try:
            installed_packages = await self.ssh.get_installed_packages(host)
        except Exception as e:
            return {"host": host, "status": "error", "message": str(e)}

        # 3. Analyze (Simplified Logic)
        # In a real app, we would parse OVAL or use rpm-vercmp.
        # Here we look for the package name in the 'affected_release' or 'package_state' section of CVE data.
        
        affected_packages = cve_data.get("affected_release", [])
        # Also check 'package_state' for unpatched items
        package_state = cve_data.get("package_state", [])

        vulnerable_found = []

        # Check against 'affected_release' (Fixed versions)
        for affected in affected_packages:
            # affected entry usually has: {'package': 'kernel-...', 'cpe': '...'}
            pkg_name_full = affected.get("package", "")
            # Extract name (very rough parsing, assuming name-version-release)
            # Real implementation needs robust RPM parsing
            pkg_name = self._extract_name(pkg_name_full)
            
            for installed in installed_packages:
                if installed.startswith(pkg_name):
                    # Found a matching package name. 
                    # In a real scenario, compare versions. 
                    # For this MVP, we flag it if it matches the name and the CVE is listed for this OS.
                    vulnerable_found.append({
                        "package": installed,
                        "advisory": affected.get("advisory"),
                        "fix_version": pkg_name_full
                    })

        status = "vulnerable" if vulnerable_found else "clean"

        return {
            "host": host,
            "cve": cve_id,
            "status": status,
            "details": vulnerable_found,
            "os_release": await self.ssh.get_os_release(host)
        }

    def _extract_name(self, rpm_string: str) -> str:
        # Very basic extraction: kernel-4.18.0 -> kernel
        # This is fragile and should be replaced by a proper library
        parts = rpm_string.rsplit('-', 2)
        return parts[0] if len(parts) > 0 else rpm_string
