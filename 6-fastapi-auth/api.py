
# API
from datetime import timedelta

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, select
from sqlalchemy.orm import selectinload, sessionmaker

from modelos import Categoria, Producto, Proveedor, Usuario
from schemas import ProductoCreate, ProductoUpdate, CategoriaCreate, ProveedorCreate, UsuarioCreate
from security import crear_access_token, crear_hash_password, verificar_password, verificar_token

engine = create_engine("postgresql+psycopg:///productos")
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:5173"],
    allow_methods=["POST","GET","DELETE"],
    allow_headers=["*"]
)
Session = sessionmaker(engine)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

# Usuarios
def obtener_usuario_actual(token: str = Depends(oauth2_scheme)):
        with Session() as session:
            payload = verificar_token(token)
            if payload is None:
                raise HTTPException(status_code=401, detail="Token inválido")
            
            username = payload.get("sub")
            if username is None:
                raise HTTPException(status_code=401, datail="Datos inválidos")
            
            usuario = session.execute(
                select(Usuario)
                .where(Usuario.username == username)
            ).scalar_one_or_none()
            
            return usuario

def obtener_usuario_admin(
    usuario_actual: Usuario = Depends(obtener_usuario_actual)
) -> Usuario:
    if not usuario_actual.is_superuser:
        raise HTTPException(
	            status_code=403,
            detail="Se requieren permisos de administrador",
        )
    return usuario_actual

@app.delete("/usuarios/{id}", status_code=204, tags=["Usuarios"])
def eliminar_usuario(id: int):
    with Session() as session:
        usuario = session.get(Usuario, id)
        if not usuario:
            raise HTTPException(status_code=404, detail = "Usuario no encontrado")
        session.delete(usuario)
        session.commit()
        return {"mensaje": "Usuairo eliminado correctamente"}

# Productos
@app.get("/productos", status_code=200, tags=["Productos"])
def listar_productos(usuario = Depends(obtener_usuario_actual)): 
    with Session() as session:
        productos = session.execute(select(Producto)
                                    .options(selectinload(Producto.proveedores))
                                    ).scalars().all()
        return productos

@app.post("/productos/", status_code=201, tags=["Productos"])
def insertar_producto(producto: ProductoCreate):
    with Session() as session:

        nuevo_producto = Producto(**producto.model_dump(exclude={"proveedor_ids"})) #Producto(nombre = producto.nombre, precio = producto.precio)
        if producto.proveedor_ids:
            nuevos_proveedores = session.execute(select(Proveedor)
                                        .where(Proveedor.id.in_(producto.proveedor_ids))
                                        ).scalars().all()
            nuevo_producto.proveedores = nuevos_proveedores
        session.add(nuevo_producto)
        session.commit()
        session.refresh(nuevo_producto)
        return nuevo_producto
       
@app.get("/productos/{producto_id}", status_code=200, tags=["Productos"])
def obtener_producto(producto_id: int):
    with Session() as session:
        producto = session.get(Producto, producto_id)
        if producto is None:
            raise HTTPException(status_code=404, detail="producto no encontrado")
        return producto

@app.delete("/productos/{id}", status_code=204, tags=["Productos"])
def eliminar_producto(id: int, admin = Depends(obtener_usuario_admin)):
    with Session() as session:
        producto = session.get(Producto, id)
        if not producto:
            raise HTTPException(status_code=404, detail = "Producto no encontrado")
        session.delete(producto)
        session.commit()
        return {"mensaje": "Producto eliminado correctamente"}


@app.patch("/productos/{id}", status_code=200, tags=["Productos"])
def actualizar_producto(id: int,data_actualizar: ProductoUpdate):
    with Session() as session:
        producto = session.get(Producto, id)
        if not producto:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        
        print(data_actualizar.model_dump(exclude_unset=True))
        dict_act = data_actualizar.model_dump(exclude_unset=True, exclude = {"proveedor_ids"})
        for clave, valor in dict_act.items():
            setattr(producto, clave, valor)
            
        if data_actualizar.proveedor_ids is not None:
            nuevos_proveedores = session.execute(select(Proveedor)
                                        .where(Proveedor.id.in_(data_actualizar.proveedor_ids))
                                        ).scalars().all()
        
            producto.proveedores = nuevos_proveedores
        session.commit()
        session.refresh(producto)
        return producto

# Categorias
@app.get("/categorias", status_code= 200, tags=["Categorias"])
def listar_categorias():
    with Session() as session:
        categorias = session.execute(select(Categoria)).scalars().all()
        return categorias
    
@app.post("/categorias/",status_code=201, tags=["Categorias"])
def insertar_categoria(categoria: CategoriaCreate):
    with Session() as session:
        nueva_categoria = Categoria(**categoria.model_dump())
        session.add(nueva_categoria)
        session.commit()
        session.refresh(nueva_categoria)
        return nueva_categoria

# Proveedores
@app.post("/proveedores", tags=["Proveedores"])
def insertar_proveedor(proveedor: ProveedorCreate):
    with Session() as session:
        nuevo_proveedor = Proveedor(**proveedor.model_dump())
        session.add(nuevo_proveedor)
        session.commit()
        session.refresh(nuevo_proveedor)
        return nuevo_proveedor
    
@app.get("/proveedores", status_code= 200, tags=["Proveedores"])
def listar_proveedores():
    with Session() as session:
        categorias = session.execute(select(Proveedor)).scalars().all()
        return categorias
# Usuarios
@app.post("/usuarios", status_code=201, tags=["Usuarios"])
def insertar_usuario(usuario: UsuarioCreate):
    with Session() as session:
        nuevo_usuario = Usuario(**usuario.model_dump(exclude="password"))
        nuevo_usuario.hashed_password = crear_hash_password(usuario.password)
        session.add(nuevo_usuario)
        session.commit()
        session.refresh(nuevo_usuario)
        return nuevo_usuario
    
# uv add "pwdlib[argon2]" pyjwt
@app.get("/usuarios", tags=["Usuarios"])
def listar_usuarios( ):
     with Session() as session:
        usuarios = session.execute(select(Usuario)).scalars().all()
        return usuarios
@app.post("/login")
def login(credenciales_usuario: OAuth2PasswordRequestForm = Depends()):
    with Session() as session:
        usuario = (session.execute(
            select(Usuario)
            .where(Usuario.username == credenciales_usuario.username))
        ).scalar_one_or_none()
        if not usuario:
            raise HTTPException(status_code = 404, detail="No valido")
        
        if not verificar_password(credenciales_usuario.password, usuario.hashed_password):
            raise HTTPException(status_code=401, detail= "Usuario o contraseña incorrecta")
        
        data_user = {"sub":usuario.username, "id":usuario.id}
        access_token_expires = timedelta(minutes=1)
        access_token = crear_access_token(data=data_user, expires_delta = access_token_expires)
        return {"access_token": access_token, "token_type":"bearer"}
        #return {"mensaje":" Login exitoso"}
        
                   