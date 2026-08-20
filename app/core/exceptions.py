from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.domain.error import DomainError
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging

logger = logging.getLogger(__name__)

def traduzir_erro_pydantic(tipo: str) -> str:
    traducoes = {
        'missing': 'Este campo é de preenchimento obrigatório.',
        'string_too_short': 'O texto digitado é muito curto.',
        'string_too_long': 'O texto digitado ultrapassou o limite de caracteres.',
        'value_error.email': 'O e-mail informado não possui um formato válido.',
        'value_error': 'O valor informado não é válido.',
        'type_error.integer': 'O sistema esperava um número inteiro.',
        'type_error.float': 'O sistema esperava um valor numérico.',
        'type_error.bool': 'O sistema esperava um valor verdadeiro ou falso.',
        'value_error.any_str.min_length': 'O texto digitado é muito curto.',
        'value_error.any_str.max_length': 'O texto digitado é muito longo.'
    }
    
    for chave, traducao in traducoes.items():
        if chave in tipo:
            return traducao
            
    return 'Valor informado inválido ou formato incorreto.'

async def domain_exception_handler(request: Request, exc: DomainError):
    return JSONResponse(
        content={
            'mensagem': exc.message, 
            'detail': exc.message,
            'tipo': 'erro_negocio'
        },
        status_code=exc.code
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    erros_formatados = []
    
    for err in exc.errors():
        campo = str(err.get('loc')[-1]) if err.get('loc') else 'desconhecido'
        if campo in ['body', 'query', 'path']:
            campo = 'formulário'
            
        mensagem_amigavel = traduzir_erro_pydantic(err.get('type', ''))
        erros_formatados.append(f'{campo}: {mensagem_amigavel}')
    
    mensagem_final = 'Encontramos problemas nos dados enviados: ' + ' | '.join(erros_formatados)
    
    return JSONResponse(
        content={
            'mensagem': mensagem_final,
            'detail': mensagem_final,
            'tipo': 'erro_validacao',
            'erros_detalhados': erros_formatados
        },
        status_code=422
    )

async def integrity_exception_handler(request: Request, exc: IntegrityError):
    logger.error(f'Erro de integridade no banco: {str(exc)}')
    mensagem = 'Já existe um registro com estes mesmos dados exclusivos (como e-mail ou telefone) no nosso sistema.'
    return JSONResponse(
        content={
            'mensagem': mensagem,
            'detail': mensagem,
            'tipo': 'erro_integridade'
        },
        status_code=400
    )

async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f'Erro interno não tratado: {str(exc)}')
    mensagem = 'Puxa, ocorreu um erro inesperado em nossos servidores. Nossa equipe técnica já foi notificada. Por favor, tente novamente em instantes.'
    return JSONResponse(
        content={
            'mensagem': mensagem,
            'detail': mensagem,
            'tipo': 'erro_interno'
        },
        status_code=500
    )

async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    mensagem = exc.detail if isinstance(exc.detail, str) else 'Erro de requisição.'
    return JSONResponse(
        content={
            'mensagem': mensagem,
            'detail': mensagem,
            'tipo': 'erro_http'
        },
        status_code=exc.status_code
    )
