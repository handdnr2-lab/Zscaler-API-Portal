from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Tenant(Base):
    __tablename__ = "tenants"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)
    main_domain = Column(String, nullable=False)
    sub_domain = Column(String, nullable=True)

    admin_id = Column(String, nullable=False)
    admin_password = Column(String, nullable=False)

    zia_cloud = Column(String, nullable=False)
    zia_api_key = Column(String, nullable=False)

    zpa_cloud = Column(String, nullable=True)
    zpa_api_key = Column(String, nullable=True)
