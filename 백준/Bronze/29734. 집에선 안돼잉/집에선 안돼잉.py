N, M = map(int, input().split())
T, S = map(int, input().split())

zip_add_time = S*((N-1)//8)
dzd_cnt = (M-1)//8
dok_add_time = 2*T*dzd_cnt + S*dzd_cnt

zip_tot_time = N+zip_add_time
dok_tot_time = T+M+dok_add_time

isZipFast = zip_tot_time < dok_tot_time
print('Zip' if isZipFast else 'Dok')
print(zip_tot_time if isZipFast else dok_tot_time)
