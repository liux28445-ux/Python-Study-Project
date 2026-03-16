import random

# 定义好牌的花色和大小
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
suits = ['♥', '♦', '♠', '♣']


# 生成扑克牌
def create_poker_list():
    return [f"{suit}{rank}" for rank in ranks for suit in suits]


# 洗牌
def shuffle_poker(poker_list):
    random.shuffle(poker_list)
    return poker_list


# 发牌  玩家个数 扑克的牌数 玩家手牌数
def deal_poker(new_poker_list, player_num, player_hand_num):
    # 所有玩家手牌列表
    hand_list = []
    for i in range(player_num):
        # 给玩家发5张牌
        players_poker = new_poker_list[:player_hand_num]
        # 剩余的扑克牌
        new_poker_list = new_poker_list[player_hand_num:]
        # 每次玩家5张手牌插入到列表中
        hand_list.append(players_poker)

    return hand_list


# 斗牛扑克游戏发牌函数
def douniu_game(player_num, player_hand_num):
    poker_list = create_poker_list()
    new_poker_list = shuffle_poker(poker_list)
    all_player_hand_poker = deal_poker(new_poker_list, player_num, player_hand_num)
    return all_player_hand_poker


print(douniu_game(2, 5))

for player, player_hand_poker in enumerate(douniu_game(2, 5)):
    print(f"{player}: {player_hand_poker}")
