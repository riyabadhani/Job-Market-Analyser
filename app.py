import sre_parse

import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import preprocessor,helper


st.sidebar.title("WhatsApp Chat Analyser")
#insert a file uploader
uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    #to read file as bytes:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocess(data)

    #fetch unique users
    user_list =df['user'].unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,"All")

    selected_user = st.sidebar.selectbox("Choose a user for analysis ", user_list)

    if st.sidebar.button("Analyze"):
        st.title("Top Statistics")

        num_msgs,words,media_msgs =helper.fetch_stats(selected_user,df)

        col1 , col2, col3  = st.columns(3)

        with col1:
            st.markdown("### Total Messages")
            st.title(num_msgs)

        with col2:
            st.markdown("### Total Words")
            st.title(words)

        with col3:
            st.markdown("### Media Shared")
            st.title(media_msgs)

        # monthly timeline
        st.title("Monthly Timeline")
        timeline = helper.monthly_timeline(selected_user,df)
        fig,ax = plt.subplots()
        ax.plot(timeline['time'], timeline['message'],color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        # daily timeline
        st.title("Daily Timeline")
        daily_timeline = helper.daily_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(daily_timeline['only_date'], daily_timeline['message'], color='blue')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        # activity map
        st.title('Activity Map')
        col1,col2 = st.columns(2)

        with col1:
            st.header("Most Active day")
            busy_day = helper.week_activity_map(selected_user,df)
            fig,ax = plt.subplots()
            ax.bar(busy_day.index,busy_day.values,color='purple')
            plt.xticks(rotation='vertical')
            st.pyplot(fig)

        with col2:
            st.header("Most Active month")
            busy_month = helper.month_activity_map(selected_user, df)
            fig, ax = plt.subplots()
            ax.bar(busy_month.index, busy_month.values,color='orange')
            plt.xticks(rotation='vertical')
            st.pyplot(fig)
            
        #at which time most active
        st.title("Weekly Activity Map")
        user_heatmap = helper.activity_heatmap(selected_user,df)
        fig,ax = plt.subplots()
        ax = sns.heatmap(user_heatmap)
        st.pyplot(fig)




        #for gc - most active users
        if selected_user == 'All':
            st.title("Most Active Users")
            x,newdf =helper.most_active_users(df)
            fig , ax = plt.subplots()

            col1 , col2 = st.columns(2)
            with col1:
                ax.bar(x.index, x.values, align='center',color='red')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)

            with col2:
                st.dataframe(newdf)

        #WordCloud
        st.title("Word Cloud")
        df_wc = helper.create_wordcloud(selected_user,df)
        fig,ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        #most freq words
        most_freq_df = helper.most_freq_words(selected_user,df)
        st.title("Most Frequent Words")
        fig,ax = plt.subplots()
        ax.barh(most_freq_df[0],most_freq_df[1])
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        #emoji analysis
        emoji_df = helper.emoji_helper(selected_user,df)
        st.title("Emoji Analysis")

        col1, col2 = st.columns(2)

        plt.rcParams['font.family'] = 'Segoe UI Emoji'
        with col1:
            st.dataframe(emoji_df)
        with col2:
            fig, ax = plt.subplots()
            ax.pie(emoji_df[1].head(), labels=emoji_df[0].head(), autopct="%0.2f")
            st.pyplot(fig)

