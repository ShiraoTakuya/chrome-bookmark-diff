import json

def extract_bookmarks(bookmark_data):
    bookmarks = []
    for item in bookmark_data['roots']['bookmark_bar']['children']:
        if 'children' in item:
            bookmarks.extend(extract_bookmarks_from_folder(item))
        else:
            title = item.get('name', '')
            url = item.get('url', '')
            if url:
                bookmarks.append((title, url))
    return bookmarks

def extract_bookmarks_from_folder(folder):
    bookmarks = []
    for item in folder['children']:
        if 'children' in item:
            bookmarks.extend(extract_bookmarks_from_folder(item))
        else:
            title = item.get('name', '')
            url = item.get('url', '')
            if url:
                bookmarks.append((title, url))
    return bookmarks

def main():
    # PC1のブックマークファイルパス
    pc1_bookmarks_path = r'pc1'
    # PC2のブックマークファイルパス
    pc2_bookmarks_path = r'pc2'

    # PC1とPC2のブックマークをそれぞれ抽出
    with open(pc1_bookmarks_path, 'r', encoding='utf-8') as f:
        pc1_bookmarks_data = json.load(f)
    pc1_bookmarks = extract_bookmarks(pc1_bookmarks_data)

    with open(pc2_bookmarks_path, 'r', encoding='utf-8') as f:
        pc2_bookmarks_data = json.load(f)
    pc2_bookmarks = extract_bookmarks(pc2_bookmarks_data)

    # PC2のブックマークにあってPC1のブックマークにないものを出力
    for bookmark in pc2_bookmarks:
        if bookmark not in pc1_bookmarks:
            print("Title:", bookmark[0])
            print("URL:", bookmark[1])
            print()

if __name__ == "__main__":
    main()