import streamlit as st
from score import get_transactions, calculate_score

st.set_page_config(
    page_title="Blockchain Wallet Trust Score Analyzer",
    page_icon="🔗",
    layout="centered"
)

st.title("🔗 Blockchain Wallet Trust Score Analyzer")

st.write(
    """
    Analyze Ethereum wallet activity and generate
    a trust score based on transaction history,
    network diversity and wallet maturity.
    """
)

wallet = st.text_input(
    "Enter Ethereum Wallet Address"
)

if st.button("Analyze"):

    if wallet.strip() == "":
        st.error(
            "Please enter a valid wallet address."
        )

    else:

        txs = get_transactions(wallet)

        if len(txs) == 0:
            st.error(
                "No transactions found or API issue."
            )

        else:

            results = calculate_score(txs)

            st.success(
                f"Trust Score: {results['final_score']}/100"
            )

            # Wallet Status

            if results["final_score"] >= 80:
                st.success(
                    "Wallet Status: Highly Trusted"
                )

            elif results["final_score"] >= 50:
                st.warning(
                    "Wallet Status: Moderate Trust"
                )

            else:
                st.error(
                    "Wallet Status: Low Trust"
                )

            # Score Breakdown

            st.subheader(
                "Trust Score Breakdown"
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Activity",
                    results["activity_score"]
                )

            with col2:
                st.metric(
                    "Network",
                    results["network_score"]
                )

            with col3:
                st.metric(
                    "Maturity",
                    results["maturity_score"]
                )

            st.subheader(
                "Wallet Statistics"
            )

            col4, col5 = st.columns(2)

            with col4:
                st.metric(
                    "Transactions",
                    results["tx_count"]
                )

            with col5:
                st.metric(
                    "Unique Addresses",
                    results["unique_addresses"]
                )

            st.subheader(
                "Risk Analysis"
            )

            if results["tx_count"] > 5000:
                st.write(
                    "✅ High transaction activity"
                )
            elif results["tx_count"] > 100:
                st.write(
                    "⚠️ Moderate transaction activity"
                )
            else:
                st.write(
                    "❌ Low transaction activity"
                )

            if results["unique_addresses"] > 1000:
                st.write(
                    "✅ Strong network diversity"
                )
            elif results["unique_addresses"] > 100:
                st.write(
                    "⚠️ Moderate network diversity"
                )
            else:
                st.write(
                    "❌ Limited network diversity"
                )

            st.subheader(
                "Project Summary"
            )

            st.info(
                """
                This trust score is calculated using:

                • Transaction Volume
                • Network Diversity
                • Wallet Maturity

                Data source:
                Etherscan API V2

                Project Type:
                Blockchain Analytics
                """
            )