import urllib.parse
with open('app/domain/usuarios/services/usuario_service.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Add auto-generated avatar to criar_usuario
if "https://ui-avatars.com/api/" not in content:
    content = content.replace("import uuid\n", "import uuid\nimport urllib.parse\n")
    
    old_code = """        usuario = UsuarioModel(
            id=str(uuid7()),
            nome=dto['nome'],
            email=dto.get('email'),
            telefone=dto['telefone'],
            password_hash=hashed_password,
        )"""
    new_code = """        nome_url = urllib.parse.quote_plus(dto['nome'].strip())
        default_avatar = f"https://ui-avatars.com/api/?name={nome_url}&background=2E7D32&color=fff&size=256"

        usuario = UsuarioModel(
            id=str(uuid7()),
            nome=dto['nome'],
            email=dto.get('email'),
            telefone=dto['telefone'],
            password_hash=hashed_password,
            imagem_url=default_avatar,
        )"""
    content = content.replace(old_code, new_code)
    
    with open('app/domain/usuarios/services/usuario_service.py', 'w', encoding='utf-8') as f:
        f.write(content)
