import psycopg2

conn=psycopg2.connect(host='localhost',port=5432,user='postgres',password='1234',dbname='myduka_db')

cur=conn.cursor()

def get_products():
    cur.execute('Select * from products')
    products_data=cur.fetchall()
    return products_data

def get_sales():
    cur.execute('select * from sales')
    sales_data=cur.fetchall()
    return sales_data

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
products_data1=get_products()
print(products_data1)

# def insert_products2(values):
#     cur.execute("insert into products(name,buying_price,selling_price)values(%s,%s,%s)",values)
#     conn.commit()

# product3=('laptop',48000,55000)
# insert_products2(product3)
# products_data2=get_products()
# print(products_data2)

def get_stock():
    cur.execute('select * from stock')
    stock_data=cur.fetchall()
    return stock_data

def insert_stock(values):
    cur.execute("insert into stock(pid,stock_quantity)values(%s,%s)",values)
    conn.commit()

stock1=(1,500)
stock2=(2,600)
# insert_stock(stock1)
# insert_stock(stock2)
stock_data1=get_stock()
print(stock_data1)


def insert_sales(values):
    cur.execute("insert into sales(pid,quantity)values(%s,%s)",values)
    conn.commit()

sale1=(1,20)
sale2=(2,50)
# insert_sales(sale1)
# insert_sales(sale2)
sale_data1=get_sales()
print(sale_data1)



def sales_per_day():
    cur.execute("""
                SELECT created_at::date AS sale_date, SUM(sales.quantity* products.selling_price) AS total_sales_per_day FROM
                 sales JOIN products ON sales.pid = products.id GROUP 
                BY 1 ORDER BY 1 DESC;
    """  )
    conn.commit()
    sales_daily=cur.fetchall()
    return sales_daily

def profit_per_day():
    cur.execute("""
            SELECT  created_at::date AS profit_per_day, SUM(sales.quantity * (products.selling_price - products.buying_price)) AS 
            total_profit FROM
            sales JOIN products ON sales.pid = products.id GROUP BY 1 ORDER BY 1 DESC;

    """)
    conn.commit()
    daily_profit=cur.fetchall()
    return daily_profit

def sales_per_product():
    cur.execute("""
            SELECT  name, SUM(quantity) AS total_sales_per_product FROM products
             JOIN sales ON products.id = sales.pid GROUP BY 1 ORDER BY 1 DESC;

    """)
    conn.commit()
    product_sales=cur.fetchall()
    return product_sales

def profit_per_product():
    cur.execute("""
            SELECT  name, SUM(sales.quantity * (products.selling_price - products.buying_price)) AS total_profit_per_product FROM 
            products JOIN sales ON products.id = sales.pid GROUP BY 1 ORDER BY 1 DESC;

    """)
    conn.commit()
    product_profit=cur.fetchall()
    return product_profit

def check_available_stock(pid):
    cur.execute("select sum(stock.stock_quantity) from stock where pid = %s",(pid,))
    total_stock=cur.fetchone()[0] or 0

    cur.execute("select sum(sales.quantity) from sales where pid= %s",(pid,))
    total_sold=cur.fetchone()[0] or 0

    return total_stock - total_sold

def check_user_exists(email):
    cur.execute("select * from users where email = %s",(email,))
    user=cur.fetchone()
    return user

def create_user(user_details):
    cur.execute("insert into users(full_name,email,phone_number,password)values(%s,%s,%s,%s)",user_details)
    conn.commit()



    