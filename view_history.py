import sqlite3
import os
import sys

# 设置 UTF-8 编码
sys.stdout.reconfigure(encoding='utf-8')

def view_all_history():
    """查看所有历史记录"""
    db_path = os.path.join(os.path.dirname(__file__), 'data', 'sui_an.db')
    
    if not os.path.exists(db_path):
        print("数据库文件不存在，还没有聊天记录。")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 查看所有用户
    cursor.execute('SELECT * FROM users ORDER BY created_at;')
    users = cursor.fetchall()
    
    print("=" * 60)
    print("岁安 - 聊天记录查看器")
    print("=" * 60)
    
    if not users:
        print("\n暂无用户数据。")
        conn.close()
        return
    
    print(f"\n【用户列表】共 {len(users)} 个用户")
    print("-" * 60)
    for user in users:
        print(f"用户ID: {user[0]} | 用户名: {user[1]} | 创建时间: {user[2]}")
    
    # 查看所有对话
    cursor.execute('''
        SELECT c.id, c.user_id, u.username, c.summary, c.created_at, c.updated_at 
        FROM conversations c 
        JOIN users u ON c.user_id = u.id 
        ORDER BY c.created_at;
    ''')
    conversations = cursor.fetchall()
    
    print(f"\n【对话列表】共 {len(conversations)} 个对话")
    print("-" * 60)
    for conv in conversations:
        print(f"对话ID: {conv[0]} | 用户: {conv[2]}(ID:{conv[1]})")
        print(f"摘要: {conv[3] or '无'}")
        print(f"创建: {conv[4]} | 更新: {conv[5]}")
        print("-" * 60)
    
    # 查看所有消息
    cursor.execute('''
        SELECT m.id, m.conversation_id, m.role, m.content, m.agent_type, m.created_at 
        FROM messages m 
        ORDER BY m.created_at;
    ''')
    messages = cursor.fetchall()
    
    print(f"\n【消息列表】共 {len(messages)} 条消息")
    print("=" * 60)
    
    current_conv_id = None
    for msg in messages:
        if current_conv_id != msg[1]:
            current_conv_id = msg[1]
            print(f"\n--- 对话 {current_conv_id} ---")
        
        role_icon = "[你]" if msg[2] == 'user' else "[AI]"
        agent_info = f" ({msg[4]})" if msg[4] else ""
        
        print(f"\n{role_icon} {msg[2].upper()}{agent_info}")
        print(f"时间: {msg[5]}")
        print(f"内容: {msg[3]}")
    
    print("\n" + "=" * 60)
    conn.close()

def view_conversation_detail(conv_id):
    """查看指定对话的详细记录"""
    db_path = os.path.join(os.path.dirname(__file__), 'data', 'sui_an.db')
    
    if not os.path.exists(db_path):
        print("数据库文件不存在。")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 获取对话信息
    cursor.execute('''
        SELECT c.id, u.username, c.created_at 
        FROM conversations c 
        JOIN users u ON c.user_id = u.id 
        WHERE c.id = ?;
    ''', (conv_id,))
    conv = cursor.fetchone()
    
    if not conv:
        print(f"对话 {conv_id} 不存在。")
        conn.close()
        return
    
    print("=" * 60)
    print(f"对话详情 - ID: {conv[0]}")
    print(f"用户: {conv[1]}")
    print(f"创建时间: {conv[2]}")
    print("=" * 60)
    
    # 获取消息
    cursor.execute('''
        SELECT role, content, agent_type, created_at 
        FROM messages 
        WHERE conversation_id = ? 
        ORDER BY created_at;
    ''', (conv_id,))
    messages = cursor.fetchall()
    
    print(f"\n共 {len(messages)} 条消息\n")
    
    for msg in messages:
        role_icon = "[你]" if msg[0] == 'user' else "[AI]"
        agent_info = f" ({msg[2]})" if msg[2] else ""
        
        print(f"{role_icon}{agent_info}")
        print(f"时间: {msg[3]}")
        print(f"内容: {msg[1]}")
        print("-" * 60)
    
    conn.close()

def search_messages(keyword):
    """搜索包含关键词的消息"""
    db_path = os.path.join(os.path.dirname(__file__), 'data', 'sui_an.db')
    
    if not os.path.exists(db_path):
        print("数据库文件不存在。")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT m.id, m.role, m.content, m.agent_type, m.created_at, u.username
        FROM messages m
        JOIN conversations c ON m.conversation_id = c.id
        JOIN users u ON c.user_id = u.id
        WHERE m.content LIKE ?
        ORDER BY m.created_at;
    ''', (f'%{keyword}%',))
    
    messages = cursor.fetchall()
    
    print("=" * 60)
    print(f"搜索结果: 包含 '{keyword}' 的消息")
    print("=" * 60)
    
    if not messages:
        print("\n未找到匹配的消息。")
    else:
        print(f"\n共找到 {len(messages)} 条消息\n")
        for msg in messages:
            role_icon = "[你]" if msg[1] == 'user' else "[AI]"
            print(f"{role_icon} {msg[1].upper()} | 用户: {msg[5]} | 时间: {msg[4]}")
            print(f"内容: {msg[2]}")
            print("-" * 60)
    
    conn.close()

if __name__ == "__main__":
    if len(sys.argv) == 1:
        # 默认查看所有历史
        view_all_history()
    elif sys.argv[1] == '--conv' and len(sys.argv) > 2:
        # 查看指定对话
        view_conversation_detail(int(sys.argv[2]))
    elif sys.argv[1] == '--search' and len(sys.argv) > 2:
        # 搜索消息
        search_messages(sys.argv[2])
    else:
        print("用法:")
        print("  python view_history.py              # 查看所有历史")
        print("  python view_history.py --conv 1     # 查看对话1的详情")
        print("  python view_history.py --search 关键词 # 搜索消息")
