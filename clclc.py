import streamlit as st
import re
import ipaddress as ip

class Calculadora_IP:
    def __init__(self):
        pass
    @staticmethod
    def calcular(valor):
        pattern_a = r'^(?:[1-9]|[1-9][0-9]|1[01][0-9]|12[0-6])(?:\.(?:25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})){3}$'
        pattern_b = r'^(?:12[89]|1[3-8][0-9]|19[01])(?:\.(?:25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})){3}$'
        pattern_c = r'^(?:19[2-9]|2[01][0-9]|22[0-3])(?:\.(?:25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})){3}$'

        if re.match(pattern_a, valor):
            return "Voce escolheu ip classe A"
        elif re.match(pattern_b, valor):
            return "Voce escolheu ip classe B"
        elif re.match(pattern_c, valor):
            return "Voce escolheu ip classe C"
        else:
            return "Erro você escolheu uma classe ou valor invalido"
        
    @staticmethod
    def calcular_mask_host_output_request(ip_str, mask_str):
        try:
            network_value = ip.ip_network(f"{ip_str}{mask_str}", strict=False)
            primeiro_ipaddress = str(network_value.network_address + 1)
            ultimo_ipaddress = str(network_value.broadcast_address - 1)
            possiveis_hosts_rede = network_value.num_addresses - 2
            mascara_config = str(network_value.netmask)
            return primeiro_ipaddress, ultimo_ipaddress, possiveis_hosts_rede, mascara_config
        except ValueError:
            return None, None, None, None
    
st.title("Calculadora IP")
st.header("calculadora para Ipv4 classe A, classe B, classe C")
st.write("calcular: ")

input_ip = st.text_input("Digite um endereço IP (ex: 192.168.0.1) (ex: 172.16.0.0) (ex: 10.0.0.0).")
input_macara = st.text_input("Digite a mascara no formato /8, /16, /24, (ex: /24) ")

if st.button("Verificar"):
    resultado_valor = Calculadora_IP.calcular(input_ip)
    if resultado_valor.startswith("Voce escolheu ip classe"):
        st.success(f"{input_ip} - {resultado_valor}")
        print("sucess the first request!\n")

        primeiro_ip, ultimo_ip, hosts, macara_rede = Calculadora_IP.calcular_mask_host_output_request(input_ip, input_macara)
        if primeiro_ip:
            print("calculating...\n")
            st.write(f"**Primeiro IP válido:** {primeiro_ip}")
            st.write(f"**Último IP válido:** {ultimo_ip}")
            st.write(f"**Hosts possíveis:** {hosts}")
            st.write(f"**Máscara de rede:** {macara_rede}")
            print("sucess the last request!\n")
        else:
            st.error("Mascara invalida ou combinacao de IP/ mascara incorreta ou ip incorreto.\n")
            print("Erro value not found\n")

    else:
        st.error(resultado_valor)
        print("Erro 404\n")
