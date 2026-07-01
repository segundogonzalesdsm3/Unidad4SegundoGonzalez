from repositorio import RepositorioCategoriaMySQL, RepositorioProveedorMySQL, RepositorioUsuarioMySQL
from modelos import Categoria, Proveedor, Usuario  # Ajusta los nombres si en tu archivo 'modelos.py' se llaman diferente

def poblar_base_de_datos():
    print("Iniciando carga de datos ficticios...")
    
    # 1. Insertar Categorías
    repo_cat = RepositorioCategoriaMySQL()
    categorias = ["Electrónica", "Ropa", "Hogar", "Deportes", "Juguetes"]
    for cat in categorias:
        repo_cat.crear(Categoria(nombre=cat))
    print("✅ 5 Categorías insertadas.")

    # 2. Insertar Proveedores
    repo_prov = RepositorioProveedorMySQL()
    proveedores = ["Sony México", "Adidas Latam", "Walmart Dist.", "Samsung Corp", "Nike Inc"]
    for prov in proveedores:
        repo_prov.crear(Proveedor(nombre=prov))
    print("✅ 5 Proveedores insertados.")

    # 3. Insertar Usuarios
    # # 3. Insertar Usuarios
    repo_usr = RepositorioUsuarioMySQL()
    # Usamos un diccionario o una lista de tuplas para mandar ambos datos
    usuarios = [
        {"nombre": "admin", "correo": "admin@tienda.com"},
        {"nombre": "juan_perez", "correo": "juan@tienda.com"},
        {"nombre": "maria_gomez", "correo": "maria@tienda.com"},
        {"nombre": "supervisor_1", "correo": "super@tienda.com"},
        {"nombre": "cajero_2", "correo": "cajero@tienda.com"}
    ]
    for usr in usuarios:
        repo_usr.crear(Usuario(nombre=usr["nombre"], correo=usr["correo"]))
    print("✅ 5 Usuarios insertados.")

    print("\n¡Todo listo! Ya puedes borrar o ignorar este archivo.")

if __name__ == "__main__":
    poblar_base_de_datos()