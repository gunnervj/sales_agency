from dotenv import load_dotenv
import asyncio
from sales_agency import SalesAgency
import sales_agency

load_dotenv(override=True)

if __name__ == "__main__":
    sales_agency = SalesAgency()
    asyncio.run(sales_agency.run_sales_manager())
