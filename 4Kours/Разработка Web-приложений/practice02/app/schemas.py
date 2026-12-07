from pydantic import BaseModel, ConfigDict, Field


class TrainerCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    specialization: str = Field(min_length=2, max_length=100)


class TrainerRead(TrainerCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


class ClientCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    membership: str = Field(min_length=2, max_length=50)
    trainer_id: int = Field(gt=0)


class ClientRead(ClientCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    completed: bool = False


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    completed: bool | None = None


class TaskRead(TaskCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
