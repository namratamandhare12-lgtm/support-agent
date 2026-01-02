from google import genai


class AIservice:
    def __init__(self):
        self.clinet = genai.Client()
    def generate_reply(self,prompt):

        responce = self.clinet.models.generate_content(model = "gemini-2.5-flash",contents=prompt)