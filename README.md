⚡**Calculadora de Consumo de Energia Elétrica**

💡**Sobre o Projeto:** 

Esse sistema calcula a média mensal de consumo de energia elétrica e custo aproximado de uso por mês gerado por um determinado aparelho. 

O código foi desenvolvido em Python com o intuito de praticar o conceito de entrada - processamento - saída. 

📊**Como Executá-lo:**

Para executar o programa, é necessário que o usuário, primeiramente, forneça o **nome do aparelho** que será usado como referência. Logo após, ele deve escrever, apenas em valores numéricos, a **potência em kWh** e a **média de uso diário em horas** do eletrodoméstico. 

⚙️**Funcionamento do Programa:**

A partir dessas informações, é calculado o consumo médio mensal multiplicando a potência pelas horas de uso diário, depois multiplicantdo novamente pela quantia média de dias por mês, ou seja, 30, e, por fim, dividindo por 1000. 

A fórmula fica assim: **consumo_mensal = (potencia x horas_diarias x 30)/1000**

A fim de calcular o custo mensal, basta multiplicar o consumo mensal pelo preço do kWh, para este projeto o valor de R$0,75 foi tomado como uma variável estimada e fixa da quantia.

Desse modo, a fórmula se dá por: **custo_estimado = consumo_mensal x preco_kWh(R$0,75)**

Assim, o sistema responde ao usuário o consumo de energia elétrica por mês e o custo mensal gerado pelo aparelho indicado.

🛠️**Tecnologias Utilizadas:**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-000000?style=for-the-badge&logo=github&logoColor=white)
![Energia](https://img.shields.io/badge/Energia_Elétrica-yellow?style=for-the-badge)
![VSCode](https://img.shields.io/badge/VSCode-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)

