pip3 install virtualenv
virtualenv env
.\env\Scripts\activate
pip3 install fastapi
pip3 install uvicorn
pip3 install psycopg2
pip3 install configparser
pip3 install requests
uvicorn main:app --reload
echo "If uvicorn is not working, please execute python main.py"