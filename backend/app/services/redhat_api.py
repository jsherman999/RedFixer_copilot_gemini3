import httpx
from typing import Dict, Any, Optional
from app.core.config import settings

class RedHatAPIService:
    def __init__(self):
        self.base_url = settings.REDHAT_API_BASE_URL

    async def get_cve_details(self, cve_id: str) -> Optional[Dict[str, Any]]:
        """
        Fetches details for a specific CVE from Red Hat Security Data API.
        """
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(f"{self.base_url}/cve/{cve_id}.json")
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                print(f"Error fetching CVE {cve_id}: {e}")
                return None

    async def get_rhsa_details(self, rhsa_id: str) -> Optional[Dict[str, Any]]:
        """
        Fetches details for a specific RHSA (Advisory) from Red Hat Security Data API.
        """
        # Note: The endpoint structure might vary, usually it's /cve or /oval. 
        # For RHSA, we might query the OVAL definitions or the CVRF/CSAF data.
        # Using a generic endpoint for now or assuming we map RHSA to CVEs.
        # A common pattern is querying the CVRF endpoint.
        async with httpx.AsyncClient() as client:
            try:
                # Example endpoint for CVRF
                response = await client.get(f"{self.base_url}/cvrf/{rhsa_id}.json")
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                print(f"Error fetching RHSA {rhsa_id}: {e}")
                return None
