Product Importer is a simple web application that allows users to upload a CSV file containing product information. The application stores the uploaded data in an SQLite database and displays it through a basic HTML interface. The project is built using Python, Flask, SQLite, and the OpenAI API for generating descriptions.

Technology Stack:
Python
Flask
SQLite
HTML (Jinja Templates)
OpenAI API

How to Download the Project:
Open a terminal or command prompt.
Run the following command to clone the project repository:
git clone https://github.com/Prakruthiganiga/Product_Importer.git
Open the folder-
cd Product_Importer
How to Install
Run the following command to install the required packages:
pip install flask openai pandas
Create a file named .env in the project folder and add your OpenAI API key:
OPENAI_API_KEY=your_api_key_here

How to Run:
Start the application using
python app.py
After running the above command, open your browser and go to:
http://127.0.0.1:5000

How to Use
To upload a CSV file, go to-
http://127.0.0.1:5000/upload
After uploading, the data will be saved in the database.
To view all imported products, go to-
http://127.0.0.1:5000/products
