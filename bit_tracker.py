import streamlit as st
import requests
import datetime

# 配置页面基础设置
st.set_page_config(
    page_title="BTC 实时价格监控",
    page_icon="₿",
    layout="centered"
)

def get_btc_data():
    """
    从 Binance API 获取比特币实时市场数据
    返回: dict or None
    """
    # Binance 公共 API 端点 (无需 Key)
    url = "https://api.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT"
    
    try:
        # 设置超时时间为 5 秒，防止长时间无响应
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # 检查 HTTP 请求是否成功
        
        data = response.json()
        
        # 解析并转换数据类型
        result = {
            "price": float(data['lastPrice']),
            "change": float(data['priceChange']),      # 涨跌额
            "percent": float(data['priceChangePercent']) # 涨跌幅
        }
        return result
        
    except requests.exceptions.Timeout:
        st.error("❌ 请求超时，请检查网络连接或稍后重试。")
        return None
    except requests.exceptions.RequestException as e:
        st.error(f"❌ 获取数据失败: {e}")
        return None
    except KeyError:
        st.error("❌ 数据解析错误，API 格式可能已变更。")
        return None

def main():
    # 应用标题
    st.title("₿ Bitcoin 价格追踪器")
    st.markdown("---") # 分割线
    
    # 定义刷新按钮位置（侧边栏或主界面，这里放在主界面右侧）
    # 使用 columns 布局：左边显示时间，右边显示刷新按钮
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        # 显示当前时间
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.caption(f"最后更新: {now}")
    
    with col3:
        # 刷新按钮
        if st.button("🔄 刷新价格", use_container_width=True):
            st.rerun() # Streamlit 的原生重运行机制

    # 核心数据获取与显示逻辑
    # 使用 spinner 显示加载状态
    with st.spinner("正在获取最新市场数据..."):
        btc_data = get_btc_data()

    if btc_data:
        # 格式化数据
        price_str = f"${btc_data['price']:,.2f}" # 例如: $64,230.50
        change_str = f"{btc_data['change']:+,.2f}" # 例如: +1,200.50 或 -500.00
        percent_str = f"({btc_data['percent']:+.2f}%)"

        # 使用 metric 展示核心指标
        # delta 参数会自动根据正负值改变颜色（绿涨红跌）
        st.metric(
            label="Bitcoin / USD", 
            value=price_str, 
            delta=f"{change_str} {percent_str}"
        )
        
        # 添加一些辅助信息
        st.info("💡 数据来源: Binance Public API (实时)")
    else:
        # 如果数据获取失败，显示占位符保持布局
        st.metric(
            label="Bitcoin / USD", 
            value="--.--", 
            delta="数据不可用"
        )

if __name__ == "__main__":
    main()
