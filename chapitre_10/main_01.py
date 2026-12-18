import streamlit as st
from customer_dao import CustomerDAO

# streamlit run main_01.py
def main():
    st.set_page_config(layout="wide")

    st.write("""
    Hello, *World!* :sunglasses:

    # Titre 1
    ## Titre 2

    """)
    name = st.text_input("Name ?", "")
    if st.button('click'):
        st.write("Bonjour", name)

    dao = CustomerDAO('customers.db')
    c = list(dao.findAll())
    st.table(c)


if __name__ == '__main__':
    main()