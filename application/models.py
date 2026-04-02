from app import db

class Product(db.Model):
    __tablename__ = 'products'

    pid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    pname = db.Column(db.String(100), nullable=False)
    ptype = db.Column(db.String(100), nullable=False)
    pdescription = db.Column(db.String(200))
    pquantity = db.Column(db.Integer)
    pprice = db.Column(db.Float)  

    def to_dict(self):
        return {
            'pid': self.pid,
            'pname': self.pname,
            'ptype': self.ptype,
            'pdescription': self.pdescription,
            'pquantity': self.pquantity,
            'pprice': self.pprice,
        }

    def __repr__(self):
        return (f'<pname {self.pname}, ptype {self.ptype}, '
                f'pdescription {self.pdescription}, '
                f'pquantity {self.pquantity}, pprice {self.pprice}>')


class Order(db.Model):
    __tablename__ = 'orders'

    oid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    pid = db.Column(db.Integer, nullable=False)
    pname = db.Column(db.String(100), nullable =False)
    cid = db.Column(db.Integer, nullable=False)
    caddress = db.Column(db.String(200), nullable=False)
    total_cost = db.Column(db.Float)  
    oquantity = db.Column(db.Integer)
    ostatus = db.Column(db.String(50),nullable=False)

    def to_dict(self):
        return {
            'oid': self.oid,
            'pid': self.pid,
            'pname':self.pname,
            'cid': self.cid,
            'caddress': self.caddress,
            'total_cost': self.total_cost,
            'oquantity': self.oquantity,
            'ostatus': self.ostatus
        }

    def __repr__(self):
        return (f'<OrderId {self.oid}, ProductId {self.pid}, '
                f'CustomerId {self.cid}, CustomerAddress {self.caddress}, '
                f'TotalCost {self.total_cost}, OrderQuantity {self.oquantity}'
                f'Ostatus {self.ostatus}>')
    
class Cart(db.Model):
        __tablename__ = 'cart'

        id = db.Column(db.Integer, primary_key=True,autoincrement=True)
        cid = db.Column(db.Integer,nullable=False)
        pid = db.Column(db.Integer,nullable=False)

        def to_dict(self):
             return{
                  'id':self.id,
                  'pid':self.pid,
                  'cid':self.cid
             }

        def __repr__(slef):
            return (f'<CartId {self.id}, CustomerId {self.cid}, ProductId {self.pid}>')
