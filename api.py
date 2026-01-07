import google.generativeai as genai
from dotenv import load_dotenv

import os
15

load_dotenv()


api_key = os.getenv('API_KEY')
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-flash')


def compare_reports(report1, report2):
    result = model.generate_content(f"You are a Doctor’s assistant. I will provide you with two medical reports: Report 1 (previous report) and Report 2 (new report). Your task is to analyze both reports, identify any changes in the patient's condition, and generate a detailed diagnosis based on your findings. Additionally, include:\n 1.A prescription with appropriate medications and dosages.\n 2.Recommendations for any follow-up medical tests or investigations.\n 3.A formatted report summarizing the diagnosis, prescription and required medical tests.\n\nNote: Base your response strictly on the data provided in the two reports. Ignore any prior context or external information.:{report1},{report2}")
    return result.text.replace(u'\u2013', '-')