from typing import Dict, Any

class Environment:
    def __init__(self):
        pass

class JayJagannathEnv(Environment):
    def __init__(self):
        # Your actual business data
        self.catalog = {
            "Concrete Mixer": 1000,
            "Scaffolding": 100,
            "Motor": 500
        }
        self.reset()

    def reset(self) -> Dict[str, Any]:
        """Starts the session and sets the first task."""
        self.current_task = "task_1_price"
        self.current_state = {
            "task": self.current_task,
            "inventory": self.catalog,
            "bill_request": "What is the daily rent for a 'Concrete Mixer'?"
        }
        return self.current_state