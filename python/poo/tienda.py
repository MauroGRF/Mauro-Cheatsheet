class Tienda:
    def __init__(self, name:str,
                 owner:str,
                 date_fundation:str,
                 products:dict={}
        ):
        self.name = name
        self.owner = owner
        self.date_fundation = date_fundation
        self.products = products

    def info(self):
        print("-"*32)
        print("TIENDA:", self.name)
        print("-"*32)
        print("Tienda creada en la fecha de", self.date_fundation,". Su dueño:", self.owner)

    def agregar_productos(self, name_product: str, 
                          price_product: float, 
                          description: str, 
                          category: str,
                          stock: int
        ):
        self.products[name_product]={
                "price": price_product,
                "description": description,
                "category": category,
                "stock": stock,
            }
    def obtener_producto(self, name_product):
        print("INFORMACION DE PRODUCTO:", name_product)
        print("Precio:", self.products[name_product]["price"])
        print("Categoría:", self.products[name_product]["category"])

    

los_chinos = Tienda("Los Chinos","Chin Chin Moni","11/11/2012")

los_chinos.info()
los_chinos.agregar_productos("Harina PAN",1.2,"Para hacer Arepas y Bollitos","Alimento",5)
los_chinos.obtener_producto("Harina PAN")