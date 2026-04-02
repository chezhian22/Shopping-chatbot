from models import Product, Order,Cart
from app import db

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_all_products",
            "description": "Return all products available in the shop",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_product_by_name",
            "description": "Return products that match with provided name in the shop",
            "parameters": {
                "type": "object",
                "properties": {
                    "pname": {
                        "type": "string",
                        "description": "The product name"
                    }
                },
                "required": ["pname"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_product_by_id",
            "description": "Return product that match with provided product id in the shop",
            "parameters": {
                "type": "object",
                "properties": {
                    "pid": {
                        "type": "integer",
                        "description": "The product id"
                    }
                },
                "required": ["pid"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_product_by_type",
            "description": "Return products that match with provided product type in the shop",
            "parameters": {
                "type": "object",
            "properties": {
                    "ptype": {
                        "type": "string",
                        "description": "The product type"
                    }
                },
                "required":["ptype"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "place_order",
"description": "Places an order for a customer after confirming product, customer id and address",
            "parameters": {
                "type": "object",
                "properties": {
                    "pid": {
                        "type": "integer",
                        "description": "The product id to order"
                    },"pname":{
                        "type": "string",
                        "description":"The name of the product"
                    }
                    ,
                "cid": {
                        "type": "integer",
                        "description": "The customer id placing the order"
                    },
                    "caddress": {
                        "type": "string",
                        "description": "The delivery address for the order"
                    },
                    "total_cost": {
                        "type": "number",
                        "description": "Total cost = product price × quantity ordered"
                    },
                    "oquantity": {
                        "type": "integer",
                        "description": "The quantity of the product ordered"
                    },
                    "ostatus":{
                        "type":"string",
                        "description":"Status of the order like(placed,processed,shipped,delivered,cancelled)"
                    }
                },
                "required": ["pid", "cid","pname", "caddress", "total_cost", "oquantity","ostatus"]
            }
        }
    },{
        "type": "function",
        "function": {
            "name": "get_orders",
"description": "Return all the orders by customer with given customer id",
            "parameters": {
                "type": "object",
                "properties": {
                    "cid": {
                        "type": "integer",
                        "description": "The customer id placed the orders"
                    },
                    
                },
                "required": ["cid"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_last_orders",
"description": "Return all the last 5 orders by customer with given customer id",
            "parameters": {
                "type": "object",
                "properties": {
                   
                    "cid": {
                        "type": "integer",
                        "description": "The customer id placed the orders"
                    },
                    
                },
                "required": ["cid"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_cart_products",
            "description": "Return all products that listed in the cart",
            "parameters": {
                "type": "object",
            "properties": {
                    "cid": {
                        "type": "integer",
                        "description": "The customer id added the product to cart"
                    }
                },
                "required":["cid"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "add_product_to_cart",
            "description": "Add the product to the cart",
            "parameters": {
                "type": "object",
            "properties": {
                    "cid": {
                        "type": "integer",
                        "description": "The customer id added the product to cart"
                    }
                    ,"pid":{
                        "type":"integer",
                        "description":"The product id "
                    }
                },
                "required":["cid","pid"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "cancel_order",
            "description": "Cancel the order",
            "parameters": {
                "type": "object",
            "properties": {
                    "oid": {
                        "type": "integer",
                        "description": "The order id to delete the order"
                    }
                },
                "required":["oid"]
            }
        }
    }
]


def execute_tool(tool_name, tool_args):
    if tool_name == "get_all_products":
        products = Product.query.all()
        return [p.to_dict() for p in products]

    elif tool_name == "get_product_by_name":
        pname = tool_args['pname']
        products = Product.query.filter(
            db.or_(
                Product.pname.ilike(f"%{pname}%"),
                Product.ptype.ilike(f"%{pname}%"),
                
            )
        ).all()
        return [p.to_dict() for p in products]
    elif tool_name == "get_product_by_id":
        product = Product.query.get(tool_args['pid'])
        return product.to_dict()

    elif tool_name == "get_product_by_type":
        ptype = tool_args['ptype']
        products = Product.query.filter(
            db.or_(
                Product.ptype.ilike(f"%{ptype}%"),
                Product.pname.ilike(f"%{ptype}%"),
                
            )
        ).all()
        return [p.to_dict() for p in products]

    elif tool_name == "place_order":
        product = Product.query.get(tool_args["pid"])

        if not product:
            return {"success": False, "error": "Product not found"}

        if product.pquantity < tool_args["oquantity"]:
            return {
                "success": False,
                "error": f"Insufficient stock. Only {product.pquantity} units available."
            }

        product.pquantity -= tool_args["oquantity"]

        new_order = Order(
            pid=tool_args["pid"],
            pname = tool_args["pname"],
            cid=tool_args["cid"],
            caddress=tool_args["caddress"],
            total_cost=tool_args["total_cost"],
            oquantity=tool_args["oquantity"],
            ostatus=tool_args["ostatus"],
        )
        db.session.add(new_order)
        db.session.commit()

        return {
            "success": True,
            "oid": new_order.oid,
            "message": f"Order placed successfully! Your Order ID is {new_order.oid}.",
            "product_name":product.pname,
            "product_type":product.ptype,
            "product_quantity":new_order.oquantity,
            "address":new_order.caddress
        }
    elif tool_name == "get_orders":
        orders = db.session.query(Order,Product).join(Product,Order.pid == Product.pid).filter(Order.cid == tool_args['cid']).all()
        result =[]
        for order,product in orders:
            result.append({
                "oid":order.oid,
                "pid":order.pid,
                "pname":product.pname,
                "pdescription":product.pdescription,
                "ptype":product.ptype,
                "pprice":product.pprice,
                "caddress":order.caddress,
                "total_cost":order.total_cost,
                "oquantity":order.oquantity,
                "ostatus":order.ostatus,
            })
        return result
    elif tool_name == "get_last_orders":
        orders = db.session.query(Order,Product).join(Product,Order.pid == Product.pid).filter(Order.cid == tool_args['cid']).order_by(Order.oid.desc()).limit(5).all()
        result =[]
        for order,product in orders:
            result.append({
                "pid":order.pid,
                "pname":product.pname,
                "pdescription":product.pdescription,
                "ptype":product.ptype,
                "pprice":product.pprice,
                "caddress":order.caddress,
                "total_cost":order.total_cost,
                "oquantity":order.oquantity,
            })
        return result
    elif tool_name == "get_cart_products":
        products = db.session.query(Product,Cart).join(Product,Cart.pid==Product.pid).filter(Cart.cid == tool_args['cid']).all()
        result = []
        for product,cart in products:
            result.append({
                "cartid":cart.id,
                "pid":cart.pid,
                "pname":product.pname,
                "pdescription":product.pdescription,
                "ptype":product.ptype,
                "pprice":product.pprice,
            })
        return result
    elif tool_name == "add_product_to_cart":
        product = Product.query.get(tool_args["pid"])

        if not product:
            return {"success":False,"error":"Product not found"}
        new_cart = Cart(
            pid=tool_args["pid"],
            cid=tool_args["cid"]
        )
        db.session.add(new_cart)
        db.session.commit()
        return {
            "success":True,
            "cartid":new_cart.id,
            "message":f"Cart added successfully"
        }
    elif tool_name == "cancel_order":
        order = Order.query.get(tool_args["oid"])
        if not order:
            return {"success":False,"error":"Order not found"}
        db.session.delete(order)
        db.session.commit()
        return{
            "success":True,
            "orderid":tool_args["oid"],
            "message":f"Order deleted successfully",
            "pname":order.pname,
            "oquantity":order.oquantity,
            "caddress":order.caddress,
            "total_cost":order.total_cost,
        }