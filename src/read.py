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
            new_list.append(node)
            continue
        image_var = extract_markdown_images(node.text)
        if image_var == []:
            new_list.append(node)
            continue
        current = node.text.split(f"![{image_var[0][0]}]({image_var[0][1]})", 1)
        if current[0] != "":
            new_list.append(TextNode(current[0], TextType.TEXT))
        new_list.append(TextNode(image_var[0][0], TextType.IMAGE, image_var[0][1]))
        if len(current) > 1:
            if current[1] != "":   
                new_list.extend(split_nodes_image([TextNode(current[1], TextType.TEXT)]))
    return new_list
        
 
 
 
        # if node.text_type != TextType.TEXT:
        #    raise Exception("Input should be text type")
        #for i in range(len(current)):
        #    if len(current) == 1 and "![" not in current:
        #        new_list.append(current)
        #    input = current[i]
        #    if input == "":
        #        continue
        #    if i % 2 == 0: 
        #        new_list.append(TextNode(input, TextType.TEXT))
        #    elif len(matched_list) > 1:
        #        matched_input = matched_list[m]
        #        new_list.append(TextNode(matched_input[0], TextType.IMAGE, matched_input[1]))
        #        m += 1
        #    else:
        #        new_list.append(TextNode(matched_list[0], TextType.IMAGE, matched_list[1]))
    return new_list


def extract_markdown_link(text: str):
    matched_list = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matched_list

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    pass

