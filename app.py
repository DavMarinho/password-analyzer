import streamlit as st

from analyzer import analyze
from hibp import HIBPError, check_pwned

st.set_page_config(page_title="Password Analyzer")

st.title("Password Strength Analyzer")
st.caption(
    "Entropia real + checagem de vazamento no HaveIBeenPwned. "
    "A senha nao sai do seu computador (k-anonymity)."
)

password = st.text_input("Digite uma senha", type="password")

if password:
    result = analyze(password)

    st.subheader("Forca")
    st.progress(result.score)

    c1, c2, c3 = st.columns(3)
    c1.metric("Classificacao", result.label)
    c2.metric("Entropia", f"{result.entropy_bits} bits")
    c3.metric("Tamanho", f"{result.length} chars")

    st.write(
        f"Conjunto de caracteres: {result.charset_size} simbolos possiveis. "
        f"Tempo estimado de quebra offline (GPU, 10 bi/s): "
        f"{result.crack_time_human}"
    )

    st.subheader("Vazamento (HaveIBeenPwned)")
    with st.spinner("Consultando HIBP..."):
        try:
            count = check_pwned(password)
        except HIBPError as exc:
            st.warning(str(exc))
            count = None

    if count == 0:
        st.success("Nao encontrada em nenhum vazamento conhecido.")
    elif count:
        st.error(f"Esta senha apareceu {count:,} vezes em vazamentos. Nao use.")

    with st.expander("Como a checagem e feita sem enviar a senha?"):
        st.markdown(
            "1. A senha vira hash SHA-1 localmente.\n"
            "2. So os 5 primeiros caracteres do hash sao enviados a API.\n"
            "3. O servidor devolve todos os hashes com esse prefixo.\n"
            "4. A comparacao final acontece no seu computador.\n\n"
            "O servidor nunca sabe qual senha voce consultou (k-anonymity)."
        )
