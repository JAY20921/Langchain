from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
#loads everything at once
loader = DirectoryLoader(
    path='',
    glob= '*.pdf',
    loader= PyPDFLoader
)

docs = loader.load()
print(docs[0].page_content)
print(docs[0].metadata)
#LAZY LOADING : Loads on demand For lots of documents
docs = loader.lazy_load()