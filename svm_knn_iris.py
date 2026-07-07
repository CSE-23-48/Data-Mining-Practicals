from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier

X,y=load_iris(return_X_y=True)
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

svm=SVC().fit(X_train,y_train)
knn=KNeighborsClassifier().fit(X_train,y_train)

print("SVM Accuracy:",svm.score(X_test,y_test))
print("KNN Accuracy:",knn.score(X_test,y_test))