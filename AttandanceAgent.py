class StudentAgent:

    def handle_query(self, query):

        if "complaint" in query.lower() or "serious" in query.lower():
            return "ESCALATE"
        else:
            return "Your query has been resolved by Student Agent"

class CoordinatorAgent:

    def handle_query(self, query):

        query = query.lower()

        if "attendance" in query: 
            return "Attendance is 85%."

        elif "complaint" in query or "serious" in query:
            return "Your issue is escalated to Coordinator."

        else:
    
            return 
