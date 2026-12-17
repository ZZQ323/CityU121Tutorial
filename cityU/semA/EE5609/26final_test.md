# Que1
## 1.1
一个系统可用性99.999%。假设一年365天，那么这个系统的 maximum allowable downtime is？

## 1.2

有这么一个从S-D的一个链路，5段 link，每段300m，propagation is  1μs per 100m，4个repeater 连接，每个有2μs in each direction.
在这样一个网络中，要实现CSMA/CD的检测，最小帧长是多少？ in bytes

## 1.3

一个150km的传输速率是 6Mbps的链路，然后要发一个 750B 的frame。stop and wait 链路

### i

progagtion 的时延是多少
frame 的时延是多少

### ii

计算这个链路的 U

### iii

对于 GBN，W=2，那么这样一个链路的U是多少？


# Que2

## 1


```
                router
        /         |             \
    hub1        hub2           hub3
    / | \       / | \          / | \               
A                                   B
```

A's MAC 10:16:10:3E:10:10
router-hub1 MAC:10:16:10:3E:10:01
B's MAC 10:16:30:3E:10:10

以A的视角，写从A发出去的帧。all cahe 空。

|frame| src MAC | dest MAC | purpose|
|:--:|:--:|:--:|:--:|
| 1| | | |
| 2| | | |
| 3| | | |
| 4| | | |

## 2

对于基础服务 BSS 、 延伸服务 ESS。does a ad hoc WLAN need a access point ？

# Que3

## 1

Dijkstra

## 2

least-cost

## 3

distinguish  forwarding from routing .
which job do Dijkstra do ?

# Que4 

## 1

一个UDP client 从 198.30.6.10:53000 send requset to server 196.10.0.50:1200。
请问 server 回复的时候的 src ip src port dest ip dest port 

## 2

对比 TCP 和 UDP 3点
1. reliable delivery
2. delivery order
3. connection establishment


# Que5

ADSL

## 1

这里的光猫 M 有4个任务，分别说出他们4个职责的内容。

## 2

H问DNS，从H视角画出这么多帧的 ip 和 目的

|frame| src Ip | dest Ip | purpose|
|:--:|:--:|:--:|:--:|
| 1| | | |
| 2| | | |
| 3| | | |
| 4| | | |