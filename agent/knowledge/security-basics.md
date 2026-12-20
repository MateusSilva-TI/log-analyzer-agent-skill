# Fundamentos de Segurança da Informação

Este documento reúne conceitos fundamentais de segurança da informação para orientar análises de vulnerabilidades, avaliação de riscos e recomendações de proteção.

## 1. Conceitos fundamentais

### 1.1 Vulnerabilidade

Falha técnica, de implementação ou configuração que pode comprometer a segurança de um sistema, aplicação ou infraestrutura.

### 1.2 Ameaça

Circunstância, evento ou agente capaz de explorar uma vulnerabilidade e causar danos a um ativo.

### 1.3 Risco

Combinação entre a probabilidade de ocorrência de um evento e o impacto que ele pode causar.

### 1.4 Exploração

Utilização de uma vulnerabilidade para provocar um comportamento não autorizado em um sistema.

---

## 2. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

A tríade CIA representa três princípios fundamentais da segurança da informação.

### 2.1 Confidencialidade (Confidentiality)

Garante que somente pessoas, aplicações ou sistemas autorizados tenham acesso às informações.

**Exemplo:** controle de acesso a dados pessoais e informações restritas.

### 2.2 Integridade (Integrity)

Garante que dados e sistemas permaneçam corretos, completos e protegidos contra alterações indevidas.

**Exemplo:** impedir modificações não autorizadas em registros de um banco de dados.

### 2.3 Disponibilidade (Availability)

Garante que sistemas, serviços e informações permaneçam acessíveis quando necessários.

**Exemplo:** utilização de backups, redundância e monitoramento para manter a continuidade dos serviços.

---

## 3. Classificação de severidade

A avaliação de severidade deve considerar diferentes fatores:

- Impacto potencial;
- Probabilidade de ocorrência;
- Exposição do ativo;
- Facilidade de exploração;
- Contexto e importância do ativo afetado.

### 3.1 Níveis de severidade

| Classificação | Descrição |
|---|---|
| Crítica | Risco extremo, com potencial de comprometimento amplo. |
| Alta | Impacto significativo e possibilidade plausível de exploração. |
| Média | Impacto ou probabilidade moderados. |
| Baixa | Impacto limitado ou condições específicas para exploração. |
| Informativa | Observação relevante sem risco direto demonstrado. |

**Importante:** toda classificação deve apresentar uma justificativa técnica. A severidade não deve ser atribuída apenas pelo nome ou pela categoria da vulnerabilidade.

---

## 4. Boas práticas de segurança

### 4.1 Controle de acesso

- Aplicar o princípio do menor privilégio.
- Restringir permissões conforme a necessidade de cada usuário.
- Utilizar mecanismos adequados de autenticação.

### 4.2 Desenvolvimento seguro

- Validar entradas e tratar dados conforme seu contexto.
- Utilizar consultas parametrizadas no acesso a bancos de dados.
- Adotar mecanismos apropriados de proteção contra falhas comuns em aplicações.
- Revisar códigos e configurações antes da implantação.

### 4.3 Proteção de credenciais e dados

- Armazenar senhas utilizando algoritmos apropriados de hash e salt.
- Proteger segredos, tokens e credenciais.
- Evitar exposição de informações sensíveis em arquivos, logs e evidências.
- Registrar eventos relevantes sem armazenar informações sensíveis desnecessárias.

### 4.4 Segurança de infraestrutura

- Manter sistemas e dependências atualizados.
- Segmentar redes e restringir serviços expostos.
- Configurar controles de acesso adequados.
- Monitorar eventos e atividades relevantes.

### 4.5 Continuidade e validação

- Realizar backups periódicos.
- Testar regularmente a restauração dos backups.
- Testar correções em ambientes controlados antes de aplicá-las em produção.
- Verificar se as medidas corretivas realmente resolveram o problema.

---

## 5. Referenciais de segurança

Os referenciais abaixo auxiliam na identificação, classificação e compreensão de vulnerabilidades e ameaças.

### 5.1 OWASP

Organização e projetos voltados à segurança de aplicações, incluindo recomendações e boas práticas de desenvolvimento seguro.

### 5.2 CWE (Common Weakness Enumeration)

Catálogo de tipos de fraquezas de software e hardware que podem contribuir para vulnerabilidades.

### 5.3 CVE (Common Vulnerabilities and Exposures)

Sistema de identificadores públicos utilizados para catalogar vulnerabilidades conhecidas.

### 5.4 MITRE ATT&CK

Base de conhecimento que organiza táticas e técnicas observadas em atividades de ameaças cibernéticas.

**Orientação:** utilize esses referenciais somente quando houver correspondência técnica verificável. Não associe automaticamente uma vulnerabilidade a um CVE, CWE ou técnica do MITRE ATT&CK sem evidências suficientes.

---

## 6. Orientação para o agente

Durante uma análise de segurança, utilize estes fundamentos para:

1. Identificar os conceitos relacionados ao problema.
2. Reconhecer quais princípios da tríade CIA podem ser afetados.
3. Avaliar o impacto e a probabilidade do risco.
4. Justificar a classificação de severidade.
5. Recomendar medidas defensivas adequadas.
6. Utilizar referenciais técnicos quando aplicáveis.
7. Explicar os resultados de maneira didática e fundamentada.