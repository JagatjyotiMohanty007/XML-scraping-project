import xml.etree.ElementTree as ET
import pandas as pd
from bs4 import BeautifulSoup

# ==========================================
# 1. READ BOOKS FROM data.xml USING ETREE
# ==========================================

data_xml = r"D:\DS_PRACTICE\18-06-2026\data.xml"

try:
    tree = ET.parse(data_xml)
    root = tree.getroot()

    print("\nBOOK DETAILS")
    print("-" * 30)

    for book in root.findall("book"):
        title = book.find("title").text
        author = book.find("author").text

        print(f"Title  : {title}")
        print(f"Author : {author}")
        print()

except Exception as e:
    print("Error reading data.xml:", e)


# ==========================================
# 2. READ XML USING BEAUTIFULSOUP
# ==========================================

try:
    with open(data_xml, "r", encoding="utf-8") as file:
        xml_content = file.read()

    soup = BeautifulSoup(xml_content, "xml")

    print("\nBEAUTIFULSOUP OUTPUT")
    print("-" * 30)

    for book in soup.find_all("book"):
        print("Title :", book.title.text)
        print("Author:", book.author.text)
        print()

except Exception as e:
    print("BeautifulSoup Error:", e)


# ==========================================
# 3. READ EMPLOYEES.XML INTO PANDAS
# ==========================================

employees_xml = r"D:\DS_PRACTICE\18-06-2026\employees.xml"

try:
    tree = ET.parse(employees_xml)
    root = tree.getroot()

    employee_data = []

    for emp in root.findall("employee"):
        employee_data.append({
            "ID": emp.find("id").text,
            "Name": emp.find("name").text,
            "Salary": emp.find("salary").text
        })

    df = pd.DataFrame(employee_data)

    print("\nEMPLOYEE DATAFRAME")
    print("-" * 30)
    print(df)

except Exception as e:
    print("Employee XML Error:", e)


# ==========================================
# 4. DISPLAY EMPLOYEE DETAILS
# ==========================================

try:
    tree = ET.parse(employees_xml)
    root = tree.getroot()

    print("\nEMPLOYEE DETAILS")
    print("-" * 30)

    for employee in root.findall("employee"):
        emp_id = employee.find("id").text
        name = employee.find("name").text
        salary = employee.find("salary").text

        print(f"ID     : {emp_id}")
        print(f"Name   : {name}")
        print(f"Salary : {salary}")
        print("-" * 30)

except Exception as e:
    print("Employee Details Error:", e)