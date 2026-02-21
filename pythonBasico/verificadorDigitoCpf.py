import re
import sys

entrada = input('Digite seu CPF: ')
cpf_usuario = re.sub( 
    r'[^0-9]',
    '',
    entrada
)
entrada_e_sequencial = entrada == entrada[0] * len(entrada)
if entrada_e_sequencial:
    print('Você enviou dados sequênciais.')
    sys.exit()
print(cpf_usuario)
soma = 0
contador = 10
cpf_base = cpf_usuario[:9]

for numero in cpf_base:
    soma += int(numero) * contador
    contador -= 1
resultado_prim = (soma * 10) % 11
if resultado_prim > 9:
    resultado_prim = 0
else: 
    resultado_prim = resultado_prim        
print('O primeiro digito do CPF é: ', resultado_prim)

soma_segundo = 0
contador = 11
cpf_base = cpf_usuario[:10]

for seg_numero in cpf_base:
    soma_segundo += int(seg_numero) * contador
    contador -= 1
    
resultado_seg = (soma_segundo * 10) % 11  

if resultado_seg > 9:
    resultado_seg = 0
else:
    resultado_seg = resultado_seg

print('O segundo digito do CPF é: ', resultado_seg)
print(f'Os digitos finais do CPF são: {resultado_prim}{resultado_seg}')
resultado_do_calculo = f'{cpf_base}{resultado_seg}'
if resultado_do_calculo == cpf_usuario:
    print(f'CPF válido: {cpf_base}{resultado_seg}')
else:
    print('CPF inválido')    