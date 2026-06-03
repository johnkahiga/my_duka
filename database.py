import psycopg2

conn=psycopg2.connect(host='localhost',port=5432,user='postgres',password='1234',dbname='myduka_db')

cur=conn.cursor()

cur.execute('Select * from products')
products_data=cur.fetchall()
print(products_data)

cur.execute('select * from sales')

sales_data=cur.fetchall()
print(sales_data)

# cur.execute("insert into products(name,buying_price,selling_price)values('socks',600,900)")
# conn.commit()

# print(products_data)

def insert_products(values):
    cur.execute(f"insert into products(name,buying_price,selling_price)values{values}")
    conn.commit()

product1=('phone',15000,20000)
product2=('shoes',1000,2000)

# insert_products(product1)
# insert_products(product2)

print(products_data)

def insert_products2(values):
    cur.execute("insert into products(name,buying_price,selling_price)values(%s,%s,%s)",values)
    conn.commit()

product3=('laptop',48000,55000)
insert_products2(product3)

print(products_data)