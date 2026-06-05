class AdmissionAgent:

    def process(self, query):

        query = query.lower()

        if "data science" in query:
            return {
                "agent": "Admission Agent",
                "course": "Data Science",
                "duration": "6 Months",
                "fees": "45000"
            }

        if "ai engineer" in query:
            return {
                "agent": "Admission Agent",
                "course": "AI Engineer",
                "duration": "8 Months",
                "fees": "65000"
            }

        return {
            "agent": "Admission Agent",
            "message": "Course information unavailable"
        }