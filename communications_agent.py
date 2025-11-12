from agents import Agent, function_tool
from typing import Dict
from sendgrid.helpers.mail import Mail, Email, To, Content

import sendgrid
import os

class CommunicationAgent:
    subject_instructions = "You can write a subject for a cold sales email. \
                            You are given a message and you need to write a subject for an email that is likely to get a response."
    
    html_instructions = "You can convert a text email body to an HTML email body. \
                        You are given a text email body which might have some markdown \
                        and you need to convert it to an HTML email body with simple, clear, compelling layout and design."

    def __init__(self):
        self.subject_writer = Agent(name="Email subject writer", instructions=self.subject_instructions, model="gpt-4o-mini")
        self.html_converter = Agent(name="HTML email body converter", instructions=self.html_instructions, model="gpt-4o-mini")

        self.subject_writing_tool = self.subject_writer.as_tool(tool_name="subject_writer", tool_description="Write a subject for cold sales email")
        self.html_converter_tool = self.html_converter.as_tool(tool_name="html_comverter", tool_description="Convert a text email body to an HTML email body")
    
    @function_tool
    def send_html_email(subject: str, html_body: str) -> Dict[str, str]:
        """ Send out an email with the given subject and HTML body to all sales prospects """
        sg = sendgrid.SendGridAPIClient(api_key=os.environ.get('SENDGRID_API_KEY'))
        from_email = Email(os.environ.get('FROM_EMAIL')) 
        to_email = To("vijay.nair86S@gmail.com")
        content = Content("text/html", html_body)
        mail = Mail(from_email, to_email, subject, content).get()
        sg.client.mail.send.post(request_body=mail)
        return {"status": "success"}

    def get_tools(self):
        tools = [self.subject_writing_tool, self.html_converter_tool, self.send_html_email]
        return tools

    def get_communication_agent(self):
        instructions = "You are an email formatter and sender. You receive the body of an email to be sent. \
                You first use the subject_writer tool to write a subject for the email, then use the \
                html_converter tool to convert the body to HTML. \
                Finally, you use the send_html_email tool to send the email with the subject and HTML body."

        agent = Agent("Communications Agent",
                    instructions=instructions,
                    tools=self.get_tools(),
                    model="gpt-4o-mini",
                    handoff_description="Convert an email to HTML and send it")
        return agent
