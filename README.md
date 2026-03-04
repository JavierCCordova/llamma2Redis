#redi worked

sudo apt install redis-server
sudo systemctl enable redis
sudo systemctl start redis

pip install redis

# cambio de puerto
 - sudo vim /etc/redis/redis.conf
 - systemctl status redis-server.service
 - systemctl start redis-server.service 
 - sudo redis-server /etc/redis/redis.conf
 - redis-cli -p 6380 ping