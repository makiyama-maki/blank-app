import streamlit as st

# アプリのタイトル
st.title("💸 シンプル家計簿シミュレーター")

# --- サイドバー：設定 ---
st.sidebar.header("基本設定")

# 収入の入力
st.sidebar.subheader("💰 収入の見込み")
income_parttime = st.sidebar.number_input("アルバイト代 (円)", min_value=0, value=80000, step=1000)
income_allowance = st.sidebar.number_input("仕送り (円)", min_value=0, value=30000, step=1000)
income_other = st.sidebar.number_input("その他収入 (円)", min_value=0, value=0, step=1000)

total_income = income_parttime + income_allowance + income_other

# 目標と上限の設定
st.sidebar.subheader("🎯 目標・制限")
target_savings = st.sidebar.number_input("今月の目標貯金額 (円)", min_value=0, value=20000, step=1000)
spending_limit = st.sidebar.number_input("今月の支出上限 (円)", min_value=0, value=50000, step=1000)

# --- メイン画面：入力と計算 ---

st.header("📊 今月の状況")

# 現在の支出入力をシミュレート（実際にはDBなどから取得する部分）
current_spending = st.number_input("現在の合計支出を入力してください (円)", min_value=0, value=0, step=500)

# 計算ロジック
remaining_budget = spending_limit - current_spending
estimated_savings = total_income - current_spending

# --- 結果の表示 ---

# 3つのカラムで主要な数値を表示
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("総収入", f"{total_income:,} 円")

with col2:
    # 支出上限までの残り。マイナスになったら赤字表示
    st.metric("あと使える額", f"{remaining_budget:,} 円", 
              delta=f"-{current_spending:,} 消費済", delta_color="normal")

with col3:
    # 予測貯金額
    st.metric("予測貯金額", f"{estimated_savings:,} 円")

# アドバイス表示
st.divider()
st.subheader("💡 診断")

if estimated_savings >= target_savings:
    st.success(f"順調です！目標の {target_savings:,} 円を達成できそうです。")
else:
    gap = target_savings - estimated_savings
    st.warning(f"目標貯金額まであと {gap:,} 円足りません。支出を抑えるか、収入を増やす必要があります。")

if remaining_budget < 0:
    st.error(f"警告：支出上限を {abs(remaining_budget):,} 円オーバーしています！")
elif remaining_budget < (spending_limit * 0.1):
    st.info("支出上限まで残りわずかです。")

# 内訳の簡単な可視化
st.divider()
st.write("### 収支バランスの見込み")
progress_val = min(max(current_spending / spending_limit if spending_limit > 0 else 0, 0.0), 1.0)
st.write(f"支出上限の消化率: {int(progress_val * 100)}%")
st.progress(progress_val)
