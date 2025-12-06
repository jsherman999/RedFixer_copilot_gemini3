from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from app.core.config import settings
import json
from typing import List

class LLMAnalyzer:
    def __init__(self):
        # Initialize LLM. In production, handle missing keys gracefully.
        self.llm = ChatOpenAI(api_key=settings.OPENAI_API_KEY, model="gpt-4-turbo-preview")

    async def generate_ioc_commands(self, cve_id: str, description: str) -> List[str]:
        """
        Generates a list of safe, read-only commands to check for IoCs.
        """
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a Red Hat Enterprise Linux security expert. Your goal is to help administrators find evidence of exploitation for specific vulnerabilities."),
            ("user", "I need to check if my RHEL9 server has been compromised by {cve_id}. \n\nDescription: {description}\n\nProvide 3 specific, safe, read-only shell commands (like grep, find, ls -la) that would reveal typical artifacts left by script kiddies or known exploits for this vulnerability. Do not provide commands that modify the system. Return ONLY a JSON array of strings, e.g., [\"grep -r 'evil' /var/log\", \"find /tmp -name '*.sh'\"]")
        ])

        chain = prompt | self.llm

        try:
            response = await chain.ainvoke({"cve_id": cve_id, "description": description})
            content = response.content
            # Basic cleanup to ensure we get just the JSON list
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]
            
            commands = json.loads(content.strip())
            return commands
        except Exception as e:
            print(f"LLM Error: {e}")
            return ["echo 'LLM Analysis Failed'"]
