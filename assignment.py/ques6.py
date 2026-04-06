teamA_score = int(input('teamA_score:='))
total_over = 20
n = int(input('teamB_score:='))
if n > teamA_score:
   print('team A won the match')
if n == teamA_score:
    print('MATCH DRAW ! Possibilities of SUPER OVER MATCH')  
if n < teamA_score:
  m = int(input('teamB_current_over:='))
  over_left = total_over - m
  p = over_left * 36
  q = p+n
  if  q > teamA_score:
    print('yes! team B has possibilities to won the match')
  else :
      print('no! team B has has not possibilities to won the match')
