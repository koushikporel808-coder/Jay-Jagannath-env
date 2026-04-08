from pydantic import BaseModel

class MyEnvV4Action(BaseModel):
    message: str

class MyEnvV4Observation(BaseModel):
    echoed_message: str

class MyEnvV4Result:
    def __init__(self, observation, reward, done):
        self.observation = observation
        self.reward = reward
        self.done = done

class MyEnvV4Env:
    def __init__(self): self.steps = 0
    async def reset(self): 
        return MyEnvV4Result(MyEnvV4Observation(echoed_message="Ready"), 0.0, False)
    async def step(self, action):
        self.steps += 1
        return MyEnvV4Result(MyEnvV4Observation(echoed_message="OK"), 1.0, self.steps >= 3)
    async def close(self): pass