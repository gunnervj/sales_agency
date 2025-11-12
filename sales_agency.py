from agents import Agent, Runner, trace
from communications_agent import CommunicationAgent

class SalesAgency:

    def __init__(self) -> None:
            self.communications_agent = CommunicationAgent().get_communication_agent()

    def create_sales_agent_tools(self):
        instructions1 = "You are a sales agent working for BigMarketAI, \
                        a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
                        You write professional, serious cold emails."

        instructions2 = "You are a humorous, engaging sales agent working for BigMarketAI, \
                        a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
                        You write witty, engaging cold emails that are likely to get a response."

        instructions3 = "You are a busy sales agent working for BigMarketAI, \
                        a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
                        You write concise, to the point cold emails."

        agent1 = self.create_agent("Professional Sales Agent", instructions1)
        agent2 = self.create_agent("Engaging Sales Agent", instructions2)
        agent3 = self.create_agent("Busy sales agent", instructions3)

        tool1 = agent1.as_tool(tool_name="agent1", tool_description="Professional Email Agent")
        tool2 = agent2.as_tool(tool_name="agent2", tool_description="Engaging Email Agent")
        tool3 = agent3.as_tool(tool_name="agent3", tool_description="Concise Email Agent")

        return [tool1, tool2, tool3]

    def create_agent(self, name, instructions):
       return Agent(name = name,
                    instructions = instructions,
                    model = "gpt-4o-mini")

    def create_sales_manager(self):
        sales_manager_instructions = """
            You are a Sales Manager at ComplAI. Your goal is to find the single best cold sales email using the sales_agent tools.
            
            Follow these steps carefully:
            1. Generate Drafts: Use all three sales_agent tools to generate three different email drafts. Do not proceed until all three drafts are ready.
            
            2. Evaluate and Select: Review the drafts and choose the single best email using your judgment of which one is most effective.
            You can use the tools multiple times if you're not satisfied with the results from the first try.
            
            3. Handoff for Sending: Pass ONLY the winning email draft to the 'Email Manager' agent. The Email Manager will take care of formatting and sending.
            
            Crucial Rules:
            - You must use the sales agent tools to generate the drafts — do not write them yourself.
            - You must hand off exactly ONE email to the Email Manager — never more than one.
            """
        sales_manager = Agent(name="Sales Manager", instructions=sales_manager_instructions,
                        tools=self.create_sales_agent_tools(), 
                        handoffs= [self.communications_agent],
                        model="gpt-4o-mini")
        return sales_manager



    async def run_sales_manager(self):
        message = "Send a cold sales email addressed to 'Dear CEO'"
        with trace("Sales manager"):
            result = await Runner.run(self.create_sales_manager(), message)