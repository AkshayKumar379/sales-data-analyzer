""" creating a program that analyses sales data"""

sales_data=[
        {'product': 'Laptop', 'price': 999, 'quantity': 2},
        {'product': 'Mouse', 'price': 25, 'quantity': 5},
        {'product': 'Keyboard', 'price': 75, 'quantity': 3},
        {'product': 'Monitor', 'price': 300, 'quantity': 1}
    ]



def sales_data_analyzer(data):

    if not data:
        return {
            'total_revenue': 0,
            'total_items_sold': 0,
            'most_popular_product': None,
            'highest_revenue_product': None,
            'high_demand_products': []
        }




    total_revenue=0
    total_items_sold=0
    popular_product=""
    max_qunaity=0
    highest_revenue=0
    highest_revenue_product=""
    high_demand_product=[]


    for item in data:
        current_quantity=item["quantity"]
        current_product=item["product"]
        products_quantity=item["quantity"]


        """calculating total revenue"""

        total_revenue=total_revenue+(item["price"]*item['quantity'])
    


        """calculating total items sold"""

        total_items_sold+=item["quantity"]



        """Most popular product (highest quantity sold)"""

        if current_quantity>max_qunaity:
            max_qunaity=current_quantity
            popular_product=current_product




        """highest revenue product """

        current_revenue=item["price"]*item["quantity"]
        if current_revenue>highest_revenue:
            highest_revenue=current_revenue
            highest_revenue_product=item["product"]





        """ find high-demand product """

        if products_quantity>3:
            
            high_demand_product.append(item["product"])
            

    return {

        "total revenue":total_revenue,
        'total items sold':total_items_sold,
        "most popular product":popular_product,
        "highest revenue product":highest_revenue_product,
        "high demand product":high_demand_product

    }





if __name__=="__main__":
    
    test_result=sales_data_analyzer(sales_data)
    
    print("total revenue:",test_result["total revenue"])
    print("Total Items Sold:", test_result['total items sold'])
    print("Most Popular Product:", test_result['most popular product'])
    print("Highest Revenue Product:", test_result['highest revenue product'])
    print("High Demand Products:", test_result['high demand product'])