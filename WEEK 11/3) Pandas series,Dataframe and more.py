import pandas as pd
scores = pd.read_csv('scores.csv')
#print(scores,type(scores)) #DataFrame.....
print(scores['CardNo'], type(scores['CardNo']))
print(scores.head())
print(scores.tail())
#print(scores[scores['Gender']=='M']['Total'].max())
#print(scores[scores['Physics']>85])
#print(scores[scores['Physics'].between(70,85)])
#print(scores[scores['Physics'].between(70,85)].shape[0])
'''subject = ['Mathematics','Physics','Chemistry']
for sub in subject:
    print('Above 85 in',sub)
    avg = scores[sub].mean()
    '''
    #print(scores[(scores['Gender']== 'F') & (scores[sub]>avg)].shape[0])
     #print(scores[(scores['Gender']== 'M') & (scores[sub]>avg)].shape[0])
#print(scores.groupby('Gender').groups)     