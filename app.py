import streamlit as st

st.set_page_config(
    page_title="whoami | Wesley Luna",
    page_icon="terminal",
    layout="centered",
)

def main():
    st.code("$ whoami", language="bash")
    st.title("Wesley Luna")
    st.subheader("Analytics Engineer · Data Analyst")
    st.caption("SQL · Python · ETL/ELT · Modelagem de Dados · Cloud & IA")

    st.divider()

    st.markdown("### Sobre")
    st.write(
        "Construo pipelines, modelos de dados e aplicações analíticas para "
        "transformar dados brutos em decisões claras. Atualmente focado em "
        "engenharia analítica, orquestração em cloud e agentes de IA aplicados "
        "a negócios, com base em segurança da informação e automação em Linux."
    )

    st.markdown("### Stack")
    st.markdown(
        """
        - **Linguagens & Processamento:** Python, SQL, PySpark, Pandas, SQLAlchemy
        - **Engenharia & Orquestração:** Databricks, dbt Core, Apache Airflow, ETL/ELT, Modelagem Relacional
        - **Bancos de Dados & Cloud:** PostgreSQL, AWS, GCP, Azure
        - **Analytics & Apps:** Power BI, Streamlit, FastAPI
        - **Dev & Infra:** Git, GitHub, Docker, Linux
        - **IA & Diferencial:** Agentes de IA, workflows automatizados, Cibersegurança (OWASP, Burp Suite)
        """
    )

    st.divider()

    st.markdown("### Contato")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.link_button("GitHub", "https://github.com/well0x01", use_container_width=True)
    with col2:
        st.link_button("LinkedIn", "https://www.linkedin.com/in/well0x01", use_container_width=True)
    with col3:
        st.link_button("X / Twitter", "https://x.com/well0x01", use_container_width=True)
    with col4:
        st.link_button("E-mail", "mailto:wesleyluna@protonmail.com", use_container_width=True)

    st.caption("POC rodando em container Docker + Streamlit no Render.")

if __name__ == "__main__":
    main()
```[cite: 3]
