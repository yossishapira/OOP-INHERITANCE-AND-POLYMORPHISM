class Agent:
    total_agent = 0
    def __init__(self,code_name:str):
        self.code_name = code_name
        self._clearance_level = 0
        Agent.total_agent += 1
    def report(self):
        print(
            f"Agent: {self.code_name}, Clearance Leve: {self._clearance_level}"
            )
    def get_clearance_level(self):
        return self._clearance_level
    
    def set_clearance_level(self,value):
        if 0 < value < 11:
            self._clearance_level = value
        
    @staticmethod
    def get_total_agents():
        print(f"Current number of agents:,{Agent.total_agent}" )


class Mission:
    def __init__(self,mission_name:str,target_location:str,assigned_agent:Agent):
        self.mission_name = mission_name
        self.target_location = target_location
        self.assigned_agent = assigned_agent
    def brief(self):
        print(
            f"Mission: {self.mission_name},Target: {self.target_location},Agent: {self.assigned_agent.code_name}"
            )
        
class FieldAgent(Agent):
    def __init__(self, code_name, region:str):
        super().__init__(code_name)
        self.region = region
    def report(self):
        print( f"Agent: {self.code_name}, Clearance Leve: {self._clearance_level}, region: {self.region}")

class CyberAgent(Agent):
    def __init__(self, code_name,specialty):
        super().__init__(code_name)
        self.specialty = specialty
    def report(self):
        print( f"Agent: {self.code_name}, Clearance Leve: {self._clearance_level}, specialty: {self.specialty}")






agent = [Agent("dodo"),FieldAgent("avi","Beirut"),CyberAgent("david","Arabs")]
for i in agent:
    i.set_clearance_level(5)
    i.report()
Agent.get_total_agents()

