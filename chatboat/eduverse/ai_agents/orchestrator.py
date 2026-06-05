from .admission_agent import AdmissionAgent
from .student_support_agent import StudentSupportAgent
from .academic_agent import AcademicAgent
from .placement_agent import PlacementAgent
from .finance_agent import FinanceAgent
from .hr_agent import HRAgent
from .analytics_agent import AnalyticsAgent


class Orchestrator:

    def __init__(self):

        self.admission = AdmissionAgent()
        self.student = StudentSupportAgent()
        self.academic = AcademicAgent()
        self.placement = PlacementAgent()
        self.finance = FinanceAgent()
        self.hr = HRAgent()
        self.analytics = AnalyticsAgent()

    def route(self, query):

        query = query.lower()

        if "course" in query:
            return self.admission.process(query)

        elif "attendance" in query:
            return self.student.attendance()

        elif "assignment" in query:
            return self.student.assignment()

        elif "roadmap" in query:
            return self.academic.roadmap()

        elif "resume" in query:
            return self.placement.resume_analysis()

        elif "job" in query:
            return self.placement.job_recommendation()

        elif "fee" in query:
            return self.finance.fee_status()

        elif "leave" in query:
            return self.hr.leave_status()

        elif "dashboard" in query:
            return self.analytics.dashboard()

        return {
            "message": "Unable to identify request"
        }