 sales_per_day 
SELECT created_at::date AS sale_date, SUM(sales.quantity* products.selling_price) AS total_sales_per_day FROM sales JOIN products ON sales.pid = products.id GROUP BY 1 ORDER BY 1 DESC; GROUP BY 1 ORDER BY 1 DESC;

<!-- profit_per_day  --> 
SELECT  created_at::date AS profit_per_day, SUM(sales.quantity * (products.selling_price - products.buying_price)) AS total_profit FROM sales JOIN products ON sales.pid = products.id GROUP BY 1 ORDER BY 1 DESC;

<!-- sales_per_product -> 
SELECT  name, SUM(quantity) AS total_sales_per_product FROM products JOIN sales ON products.id = sales.pid GROUP BY 1 ORDER BY 1 DESC;

profit_per_product
SELECT  name, SUM(sales.quantity * (products.selling_price - products.buying_price)) AS total_profit_per_product FROM products JOIN sales ON products.id = sales.pid GROUP BY 1 ORDER BY 1 DESC;

class horse:
    identity:horse
    state:name,age,breed,can_race
    behavior:run,eat,

class student:
    identity:student
    state:name,student_no,course,age
    behaviour:learn,sleep,eat

class car:
    identity:car
    state:no_plate,model,type,colour
    behaviour:transports