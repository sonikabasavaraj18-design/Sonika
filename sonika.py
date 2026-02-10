import mysql.connector
host="localhost"
user="root"
password="root"
db="sonika"
conn=mysql.connector.connect(host=host,user=user,password=password,db=db)
cur=conn.cursor()
cur.execute("select * from students")
res=cur.fetchone()
print(res)