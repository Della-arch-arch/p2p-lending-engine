from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 这一行就是“配置”的核心：它告诉程序，数据库文件叫 sql_app.db，就在当前文件夹里
SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db"

# 创建数据库引擎（相当于汽车的引擎，驱动数据库运作）
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 创建会话工厂（相当于银行柜台，之后我们通过它来存取数据）
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 所有模型的基类（相当于所有数据库表的“祖宗”）
Base = declarative_base()

# 依赖项：获取数据库会话（这个函数之后会在其他地方用到）
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()