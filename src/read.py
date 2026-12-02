from textnode import TextType, TextNode, text_node_to_html_node
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_list = []
    for line in old_nodes:
        if line.text_type != TextType.TEXT:
            new_list.append(line)
            continue 
        if delimiter in line.text:
            current = line.text.split(delimiter)
            if len(current) % 2 == 0:
                raise Exception("Missing closing delimiter")
            for i in range(len(current)):
                input = current[i]
                if input == "":
                    continue
                if i % 2 == 0:
                    new_list.append(TextNode(input, TextType.TEXT))
                else:
                    new_list.append(TextNode(input, text_type))
        else:
            new_list.append(line)
    return new_list
            
def extract_markdown_images(text: str):
    matched_list = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matched_list

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            raise Exception("Input should be text type")
        matched_list = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", node.text)
        m = 0
        current = re.split(r"[!)]",node.text)
        for i in range(len(current)):
            input = current[i]
            if input == "":
                continue
            if i % 2 == 0: 
                new_list.append(TextNode(input, TextType.TEXT))
            elif len(matched_list) > 1:
                matched_input = matched_list[m]
                new_list.append(TextNode(matched_input[0], TextType.IMAGE, matched_input[1]))
                m += 1
            else:
                new_list.append(TextNode(matched_list[0], TextType.IMAGE, matched_list[1]))
    return new_list


def extract_markdown_link(text: str):
    matched_list = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matched_list

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    pass

