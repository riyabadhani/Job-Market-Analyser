from wordcloud import WordCloud
from collections import Counter
import pandas as pd
import emoji

def fetch_stats(selected_user,df):

    if selected_user != 'All':
        df=df[df['user'] == selected_user]

        #no. fo msgs
    num_msgs = df.shape[0]
        #no. of words
    words=[]
    for message in df['message']:
        words.extend(message.split())

    #fetch no. of media
    media_msgs= df[df['message']=='<Media omitted>\n'].shape[0]

    return num_msgs,len(words),media_msgs

def most_active_users(df):
    x = df['user'].value_counts().head()
    df = round((df['user'].value_counts()/df.shape[0])*100,2).reset_index().rename(columns={'user':'name','count':'percent'})
    return x ,df

def create_wordcloud(selected_user,df):
    if selected_user != 'All':
        df=df[df['user'] == selected_user]

        # Remove media messages
    df = df[df['message'] != '<Media omitted>\n']
    df = df[df['message'] != 'group_notification']

    words = []
    f = open('stop_hinglish.txt', 'r')
    stopwords = f.read()
    for message in df['message']:
        for word in message.lower().split():
            if word not in stopwords:
                words.append(word)


    text = " ".join(words)

    wc = WordCloud(width=500, height=500, min_font_size=10, background_color="white")

    df_wc = wc.generate(text)

    return df_wc

def most_freq_words(selected_user,df):
    if selected_user != 'All':
        df=df[df['user'] == selected_user]

    #remove group notifications
    # remove media omitted
    # remove stop words

    df=df[df['message'] != '<Media omitted>\n']
    df=df[df['message'] != 'group_notification']

    words = []
    f =open('stop_hinglish.txt','r')
    stopwords = f.read()
    for message in df['message']:
        for word in message.lower().split():
            if word not in stopwords:
                words.append(word)

    return_df =pd.DataFrame(Counter(words).most_common(20))
    return return_df

def emoji_helper(selected_user,df):
    if selected_user != 'All':
        df=df[df['user'] == selected_user]

    emojis =[]
    for message in df['message']:
        emojis.extend(c for c in message if c in emoji.EMOJI_DATA)

    emoji_df=pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))
    return emoji_df

def monthly_timeline(selected_user,df):

    if selected_user != 'All':
        df = df[df['user'] == selected_user]

    timeline = df.groupby(['year', 'month_num', 'month']).count()['message'].reset_index()

    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] + "-" + str(timeline['year'][i]))

    timeline['time'] = time

    return timeline

def daily_timeline(selected_user,df):

    if selected_user != 'All':
        df = df[df['user'] == selected_user]

    daily_timeline = df.groupby('only_date').count()['message'].reset_index()

    return daily_timeline

def week_activity_map(selected_user,df):

    if selected_user != 'All':
        df = df[df['user'] == selected_user]

    return df['day_name'].value_counts()

def month_activity_map(selected_user,df):

    if selected_user != 'All':
        df = df[df['user'] == selected_user]

    return df['month'].value_counts()

def activity_heatmap(selected_user,df):

    if selected_user != 'All':
        df = df[df['user'] == selected_user]

    user_heatmap = df.pivot_table(index='day_name', columns='period', values='message', aggfunc='count').fillna(0)

    return user_heatmap