import asyncssh
import sys
from typing import List, Tuple

class SSHManager:
    def __init__(self, username: str = "root", client_keys: List[str] = None):
        self.username = username
        # If client_keys is None, asyncssh will look in default locations (~/.ssh/id_rsa, etc.)
        self.client_keys = client_keys 

    async def run_command(self, host: str, command: str) -> Tuple[str, str, int]:
        """
        Executes a command on a remote host via SSH.
        Returns (stdout, stderr, exit_status).
        """
        try:
            async with asyncssh.connect(host, username=self.username, client_keys=self.client_keys, known_hosts=None) as conn:
                result = await conn.run(command)
                return result.stdout, result.stderr, result.exit_status
        except (OSError, asyncssh.Error) as e:
            print(f"SSH connection failed to {host}: {e}", file=sys.stderr)
            return "", str(e), -1

    async def get_installed_packages(self, host: str) -> List[str]:
        """
        Retrieves the list of installed RPM packages.
        """
        stdout, stderr, status = await self.run_command(host, "rpm -qa --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\\n'")
        if status != 0:
            raise Exception(f"Failed to get packages from {host}: {stderr}")
        return stdout.strip().split('\n')

    async def get_os_release(self, host: str) -> str:
        """
        Retrieves the OS release information.
        """
        stdout, stderr, status = await self.run_command(host, "cat /etc/redhat-release")
        if status != 0:
            # Fallback or error
            return "Unknown"
        return stdout.strip()
