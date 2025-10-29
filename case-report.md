## Regulação vs Negócio

Se o cliente insistir em prosseguir com a compra mesmo após o alerta, a operação ainda pode ser realizada — desde que ele assine um Termo de Ciência, conforme permitido pela Resolução CVM nº 30.

Sendo assim, em do ponto de vista tecnológico e de compliance, o sistema da Genial deveria prever:

- Registro do Termo de Ciência no banco de dados, associado à ordem e ao cliente, garantindo rastreabilidade.

- Geração automática de log de auditoria, registrando data, hora, IP e usuário responsável pela confirmação.

- Armazenamento seguro e não editável desses registros, para consultas futuras em auditorias da CVM.

- Integração com o sistema de ordens, de modo que a compra só seja liberada após o aceite do termo.

## Desenquadramento passivo

O desenquadramento passivo ocorre quando o risco da carteira aumenta sem novas compras — por exemplo, devido à volatilidade do mercado ou reavaliação dos ativos.

Para monitorar isso, o motor de suitability pode ser executado periodicamente (diariamente ou semanalmente) com base nos preços atualizados dos ativos. Assim, o sistema recalcula automaticamente o risco da carteira e identifica se ultrapassou o limite permitido. 

A comunicação deve ser rápida e clara através do App e/ou Notificação Push, de maneira direta e mais segura.